"""The student's own study plan. Every endpoint works on the signed-in student's plan only."""
from datetime import time

from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import AcademicPeriod, Assessment, AssessmentResult, Registration, Student
from accounts.models import Role
from accounts.permissions import role_required
from students.dashboard import advanced_features
from . import scheduler
from .models import StudyAvailability, StudyPlan, StudyPlanItem

DISABLED = 'Study planning is not enabled for your department.'


def student_of(request):
    return Student.objects.select_related('curriculum_version__programme__department').filter(user=request.user).first()


def open_period():
    return AcademicPeriod.objects.filter(status=AcademicPeriod.OPEN).order_by('-start_date').first()


def plan_of(student, period, create=False):
    plan = StudyPlan.objects.filter(student=student, academic_period=period, status=StudyPlan.ACTIVE).first()
    if plan is None and create:
        plan = StudyPlan.objects.create(student=student, academic_period=period, title='Study plan', status=StudyPlan.ACTIVE)
    return plan


class ItemSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=160)
    description = serializers.CharField(allow_blank=True, allow_null=True, required=False, max_length=2000)
    offering = serializers.UUIDField(allow_null=True, required=False)
    due_date = serializers.DateField(allow_null=True, required=False)
    estimated_minutes = serializers.IntegerField(min_value=1, max_value=6000, allow_null=True, required=False)
    planned_start = serializers.DateField(allow_null=True, required=False)
    planned_end = serializers.DateField(allow_null=True, required=False)

    def validate_title(self, v):
        v = v.strip()
        if not v:
            raise serializers.ValidationError('Enter a title.')
        return v

    def validate(self, attrs):
        inst = self.context.get('item')
        start = attrs.get('planned_start', inst.planned_start if inst else None)
        end = attrs.get('planned_end', inst.planned_end if inst else None)
        if start and end and end < start:
            raise serializers.ValidationError('The planned end cannot be before the planned start.')
        if attrs.get('offering'):
            registered = Registration.objects.filter(student=self.context['student'], offering_id=attrs['offering'],
                                                     offering__academic_period=self.context['period'],
                                                     registration_status__in=('recorded', 'registered', 'completed')).exists()
            if not registered:
                raise serializers.ValidationError('Choose one of your registered courses.')
        return attrs


def item_payload(i):
    return {'study_plan_item_id': str(i.pk), 'title': i.title, 'description': i.description or '', 'due_date': i.due_date,
            'estimated_minutes': i.estimated_minutes, 'planned_start': i.planned_start, 'planned_end': i.planned_end,
            'completion_status': i.completion_status, 'offering_id': str(i.offering_id) if i.offering_id else None,
            'course_code': i.offering.course.course_code if i.offering_id else None}


class StudyBase(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def gate(self, request):
        student = student_of(request)
        if student is None:
            return None, Response({'detail': 'No student profile is linked to this account.'}, status=404)
        if not advanced_features(student)['study_plan']:
            return student, Response({'detail': DISABLED}, status=403)
        return student, None


class StudyPlanView(StudyBase):
    def get(self, request):
        student = student_of(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        if not advanced_features(student)['study_plan']:
            return Response({'eligible': False})
        period = open_period()
        if period is None:
            return Response({'eligible': True, 'period': None})
        plan = plan_of(student, period)
        items = list(plan.items.select_related('offering__course').order_by('due_date', 'title')) if plan else []
        availability = list(plan.availability.order_by('day_of_week', 'start_time')) if plan else []
        analysis = scheduler.analyse(items, availability)
        offerings = (Registration.objects.filter(student=student, offering__academic_period=period,
                                                 registration_status__in=('recorded', 'registered', 'completed'))
                     .select_related('offering__course'))
        scored = set(AssessmentResult.objects.filter(registration__student=student).values_list('assessment_id', flat=True))
        upcoming = [a for a in Assessment.objects.filter(offering__in=[r.offering for r in offerings]).select_related('offering__course')
                    if a.pk not in scored]
        return Response({
            'eligible': True, 'period': {'id': str(period.pk), 'label': period.label},
            'items': [item_payload(i) for i in items],
            'availability': [{'day_of_week': a.day_of_week, 'start_time': a.start_time.strftime('%H:%M'), 'end_time': a.end_time.strftime('%H:%M')} for a in availability],
            'courses': [{'offering_id': str(r.offering_id), 'label': f'{r.offering.course.course_code}, {r.offering.course.course_title}'} for r in offerings],
            'schedule': analysis['blocks'], 'problems': analysis['problems'], 'overloaded_periods': analysis['overloaded_periods'],
            'outstanding': analysis['outstanding'], 'suggestions': scheduler.study_suggestions(upcoming, items)})


class ItemCreateView(StudyBase):
    def post(self, request):
        student, refusal = self.gate(request)
        if refusal:
            return refusal
        period = open_period()
        if period is None:
            return Response({'detail': 'There is no open academic period to plan for.'}, status=400)
        form = ItemSerializer(data=request.data, context={'student': student, 'period': period})
        form.is_valid(raise_exception=True)
        d = dict(form.validated_data)
        offering = d.pop('offering', None)
        with transaction.atomic():
            plan = plan_of(student, period, create=True)
            item = StudyPlanItem.objects.create(study_plan=plan, offering_id=offering, completion_status='not_started', **d)
        return Response(item_payload(item), status=201)


class AvailabilityView(StudyBase):
    def put(self, request):
        """Replaces the weekly availability. Each slot: day_of_week 1-7, start_time and end_time as HH:MM."""
        student, refusal = self.gate(request)
        if refusal:
            return refusal
        period = open_period()
        if period is None:
            return Response({'detail': 'There is no open academic period to plan for.'}, status=400)
        raw = request.data.get('slots')
        if not isinstance(raw, list) or len(raw) > 42:
            return Response({'detail': 'Send up to 42 study slots.'}, status=400)
        slots = []
        for s in raw:
            try:
                day = int(s['day_of_week'])
                h1, m1 = map(int, str(s['start_time']).split(':')[:2])
                h2, m2 = map(int, str(s['end_time']).split(':')[:2])
                start, end = time(h1, m1), time(h2, m2)
            except (KeyError, TypeError, ValueError):
                return Response({'detail': 'Each slot needs a day (1-7), a start time and an end time.'}, status=400)
            if not 1 <= day <= 7 or end <= start:
                return Response({'detail': 'A slot must be on a day from 1 to 7 and end after it starts.'}, status=400)
            slots.append((day, start, end))
        for i, a in enumerate(slots):
            for b in slots[i + 1:]:
                if a[0] == b[0] and a[1] < b[2] and b[1] < a[2]:
                    return Response({'detail': 'Two study slots on the same day overlap.'}, status=400)
        with transaction.atomic():
            plan = plan_of(student, period, create=True)
            plan.availability.all().delete()
            StudyAvailability.objects.bulk_create([StudyAvailability(study_plan=plan, day_of_week=d, start_time=a, end_time=b) for d, a, b in slots])
        return Response({'saved': len(slots)})

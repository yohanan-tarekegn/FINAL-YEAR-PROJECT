"""The student's own study plan. Every endpoint works on the signed-in student's plan only."""
from datetime import time

from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from django.utils import timezone
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import AcademicPeriod, AssessmentMark, Student, StudentCourse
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
    plan = StudyPlan.objects.filter(student=student, academic_period=period).first()
    if plan is None and create:
        plan = StudyPlan.objects.create(student=student, academic_period=period, title='Study plan')
    return plan


class ItemSerializer(serializers.Serializer):
    task = serializers.CharField(max_length=200)
    student_course = serializers.UUIDField(allow_null=True, required=False)
    planned_start = serializers.DateTimeField()
    duration_minutes = serializers.IntegerField(min_value=1, max_value=1440)

    def validate_task(self, v):
        v = v.strip()
        if not v:
            raise serializers.ValidationError('Enter the task.')
        return v

    def validate_student_course(self, v):
        if v and not StudentCourse.objects.filter(pk=v, student=self.context['student'],
                                                  course_offering__academic_period=self.context['period']).exclude(
                                                      course_status=StudentCourse.DROPPED).exists():
            raise serializers.ValidationError('Choose one of your courses in this period.')
        return v


def item_payload(i):
    return {'study_plan_item_id': str(i.pk), 'task': i.task, 'planned_start': i.planned_start, 'duration_minutes': i.duration_minutes,
            'item_status': i.item_status, 'student_course_id': str(i.student_course_id) if i.student_course_id else None,
            'course_code': i.student_course.course_offering.course.course_code if i.student_course_id else None}


def deadlines_of(student_courses, today):
    """Nearest upcoming student-entered assessment per course, else the latest past one that still has no mark."""
    days = {}
    for m in AssessmentMark.objects.filter(student_course__in=student_courses, mark__isnull=True, due_at__isnull=False):
        days.setdefault(m.student_course_id, []).append(timezone.localtime(m.due_at).date())
    return {k: min((d for d in v if d >= today), default=max(v)) for k, v in days.items()}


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
        items = list(plan.items.select_related('student_course__course_offering__course').order_by('planned_start', 'task')) if plan else []
        availability = list(StudyAvailability.objects.filter(student=student).order_by('day_of_week', 'start_time'))
        courses = list(StudentCourse.objects.filter(student=student, course_offering__academic_period=period)
                       .exclude(course_status=StudentCourse.DROPPED).select_related('course_offering__course'))
        from predictions.models import PredictionResult
        warned = set()
        for r in PredictionResult.objects.filter(prediction_request__student_course__in=courses, prediction_request__request_status='completed',
                                                 prediction_request__model_version__is_approved=True).order_by('created_at'):
            (warned.add if r.is_early_warning else warned.discard)(r.prediction_request.student_course_id)  # the latest result per course decides
        analysis = scheduler.analyse(items, availability, deadlines_of(courses, timezone.localdate()), at_risk=warned)
        upcoming = list(AssessmentMark.objects.filter(student_course__in=courses, mark__isnull=True, due_at__isnull=False)
                        .select_related('student_course__course_offering__course'))
        return Response({
            'eligible': True, 'period': {'id': str(period.pk), 'label': period.label},
            'items': [item_payload(i) for i in items],
            'availability': [{'day_of_week': a.day_of_week, 'start_time': a.start_time.strftime('%H:%M'), 'end_time': a.end_time.strftime('%H:%M')} for a in availability],
            'courses': [{'student_course_id': str(r.pk), 'label': f'{r.course_offering.course.course_code}, {r.course_offering.course.title}'} for r in courses],
            'schedule': analysis['blocks'], 'problems': analysis['problems'], 'overloaded_periods': analysis['overloaded_periods'],
            'outstanding': analysis['outstanding'], 'suggestions': scheduler.study_suggestions(upcoming, items),
            'notes': [] if warned else ['No course is marked at risk by a stored estimate, so courses are not ordered by risk.']})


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
        course = d.pop('student_course', None)
        with transaction.atomic():
            plan = plan_of(student, period, create=True)
            item = StudyPlanItem.objects.create(study_plan=plan, student_course_id=course, item_status='not_started', **d)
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
            StudyAvailability.objects.filter(student=student).delete()
            StudyAvailability.objects.bulk_create([StudyAvailability(student=student, day_of_week=d, start_time=a, end_time=b) for d, a, b in slots])
        return Response({'saved': len(slots)})

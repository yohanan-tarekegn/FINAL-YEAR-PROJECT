"""Lecturer workspace. A lecturer only reaches offerings assigned to them (CourseOffering.instructor_staff); any other
offering or assessment answers 404, so the existence of other courses is not revealed."""
from datetime import date
from decimal import Decimal, InvalidOperation

from django.db import transaction
from django.db.models import Count
from django.http import Http404
from django.utils import timezone
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Assessment, AssessmentResult, CourseOffering, CourseResult, Registration, Staff
from accounts.models import AuditLog, Role
from accounts.permissions import role_required

ACTIVE_STATUSES = ('recorded', 'registered', 'completed')  # rejected and withdrawn registrations are not in the class


class LecturerView(APIView):
    permission_classes = [role_required(Role.LECTURER)]

    def staff(self, request):
        staff = Staff.objects.filter(user=request.user).first()
        if staff is None:
            raise Http404
        return staff

    def my_offerings(self, request):
        return (CourseOffering.objects.filter(instructor_staff=self.staff(request))
                .select_related('course', 'academic_period'))

    def offering(self, request, offering_id):
        return get_or_404(self.my_offerings(request), offering_id)

    def assessment(self, request, assessment_id):
        return get_or_404(Assessment.objects.filter(offering__in=self.my_offerings(request)).select_related('offering__academic_period'),
                          assessment_id)


def get_or_404(qs, pk):
    try:
        return qs.get(pk=pk)
    except qs.model.DoesNotExist:  # not found and not theirs look the same
        raise Http404


def students_in(offering):
    return offering.registrations.filter(registration_status__in=ACTIVE_STATUSES)


def offering_payload(o):
    return {'offering_id': str(o.pk), 'course_code': o.course.course_code, 'course_title': o.course.course_title,
            'credit_hours': float(o.course.credit_hours), 'section': o.section, 'period': o.academic_period.label,
            'period_status': o.academic_period.status}


class DashboardView(LecturerView):
    def get(self, request):
        today = date.today()
        offerings = list(self.my_offerings(request).filter(academic_period__status='open')
                         .annotate(n=Count('registrations', distinct=True)).order_by('course__course_code'))
        due, missing = [], 0
        for o in offerings:
            n = students_in(o).count()
            for a in o.assessments.annotate(done=Count('results')).order_by('due_date'):
                if a.done < n:
                    missing += n - a.done
                    if a.due_date and a.due_date <= today:
                        due.append({'offering_id': str(o.pk), 'course_code': o.course.course_code, 'title': a.title,
                                    'due_date': a.due_date, 'missing': n - a.done})
        return Response({
            'period': offerings[0].academic_period.label if offerings else None,
            'courses': [{**offering_payload(o), 'students': o.n} for o in offerings],
            'total_students': sum(o.n for o in offerings), 'scores_missing': missing, 'awaiting_scores': due})


class CoursesView(LecturerView):
    def get(self, request):
        rows = (self.my_offerings(request).annotate(students=Count('registrations', distinct=True),
                                                    assessment_count=Count('assessments', distinct=True))
                .order_by('-academic_period__start_date', 'course__course_code'))
        return Response([{**offering_payload(o), 'students': o.students, 'assessments': o.assessment_count} for o in rows])


def assessment_payload(a, recorded=None):
    return {'assessment_id': str(a.pk), 'title': a.title, 'assessment_type': a.assessment_type, 'weight': float(a.weight),
            'due_date': a.due_date, 'recorded': recorded if recorded is not None else a.results.count()}


class CourseDetailView(LecturerView):
    """Class list and assessments of one assigned offering."""

    def get(self, request, offering_id):
        o = self.offering(request, offering_id)
        regs = students_in(o).select_related('student__user', 'student__programme').order_by('student__student_number')
        return Response({
            **offering_payload(o), 'can_edit': o.academic_period.status != 'closed',
            'students': [{'registration_id': str(r.pk), 'student_number': r.student.student_number,
                          'full_name': r.student.user.full_name, 'programme': r.student.programme.programme_code,
                          'attempt_number': r.attempt_number, 'registration_status': r.registration_status} for r in regs],
            'assessments': [assessment_payload(a) for a in o.assessments.order_by('due_date', 'title')],
            'total_weight': float(sum(a.weight for a in o.assessments.all()))})


def clean_assessment(data, partial=False):
    out, errors = {}, {}
    for f, limit in (('title', 120), ('assessment_type', 40)):
        if f in data or not partial:
            v = str(data.get(f) or '').strip()
            if not v or len(v) > limit:
                errors[f] = f'Enter a value of up to {limit} characters.'
            out[f] = v
    if 'weight' in data or not partial:
        try:
            w = Decimal(str(data.get('weight')))
            if not w.is_finite() or w <= 0 or w > Decimal('999.99') or -w.as_tuple().exponent > 2:
                raise InvalidOperation
            out['weight'] = w
        except InvalidOperation:
            errors['weight'] = 'Enter a weight above 0 with at most 2 decimal places.'
    if 'due_date' in data:
        try:
            out['due_date'] = date.fromisoformat(data['due_date']) if data['due_date'] else None
        except (TypeError, ValueError):
            errors['due_date'] = 'Dates must look like 2026-12-31.'
    return out, errors


def refuse(errors):
    return Response({'detail': next(iter(errors.values())), 'errors': errors}, status=400)


class AssessmentCreateView(LecturerView):
    def post(self, request, offering_id):
        o = self.offering(request, offering_id)
        if o.academic_period.status == 'closed':
            return Response({'detail': 'This period is closed, so its assessments can no longer change.'}, status=400)
        data, errors = clean_assessment(request.data)
        if errors:
            return refuse(errors)
        if o.assessments.filter(title__iexact=data['title']).exists():
            return refuse({'title': 'This course already has an assessment with that title.'})
        a = Assessment.objects.create(offering=o, **data)
        AuditLog.record('assessment_created', actor=request.user, resource_type='Assessment', resource_id=a.pk, offering=str(o.pk))
        return Response(assessment_payload(a), status=201)


class AssessmentDetailView(LecturerView):
    def patch(self, request, assessment_id):
        a = self.assessment(request, assessment_id)
        if a.offering.academic_period.status == 'closed':
            return Response({'detail': 'This period is closed, so its assessments can no longer change.'}, status=400)
        data, errors = clean_assessment(request.data, partial=True)
        if errors:
            return refuse(errors)
        if 'title' in data and a.offering.assessments.filter(title__iexact=data['title']).exclude(pk=a.pk).exists():
            return refuse({'title': 'This course already has an assessment with that title.'})
        if 'weight' in data and data['weight'] != a.weight:
            too_big = a.results.filter(score__gt=data['weight']).exists()
            if too_big:
                return refuse({'weight': 'A recorded score is higher than this weight. Correct the scores first.'})
        changed = sorted(k for k, v in data.items() if getattr(a, k) != v)
        for k, v in data.items():
            setattr(a, k, v)
        a.save()
        if changed:
            AuditLog.record('assessment_updated', actor=request.user, resource_type='Assessment', resource_id=a.pk, fields=changed)
        return Response(assessment_payload(a))

    def delete(self, request, assessment_id):
        a = self.assessment(request, assessment_id)
        if a.results.exists() or a.offering.academic_period.status == 'closed':
            return Response({'detail': 'An assessment with recorded scores cannot be deleted.'}, status=400)
        pk = a.pk
        a.delete()
        AuditLog.record('assessment_deleted', actor=request.user, resource_type='Assessment', resource_id=pk)
        return Response(status=204)


class ScoresView(LecturerView):
    def get(self, request, assessment_id):
        a = self.assessment(request, assessment_id)
        return Response({'assessment': assessment_payload(a), 'can_edit': a.offering.academic_period.status != 'closed',
                         'scores': {str(r.registration_id): float(r.score) for r in a.results.all()}})

    def put(self, request, assessment_id):
        """Records or corrects scores. A score can be changed but not removed, so recorded history stays."""
        a = self.assessment(request, assessment_id)
        if a.offering.academic_period.status == 'closed':
            return Response({'detail': 'This period is closed, so its scores can no longer change.'}, status=400)
        entries = request.data.get('scores')
        if not isinstance(entries, list) or not entries or len(entries) > 1000:
            return Response({'detail': 'Send between 1 and 1000 scores.'}, status=400)
        valid = {str(r.pk): r for r in students_in(a.offering)}
        parsed, errors, seen = [], {}, set()
        for i, e in enumerate(entries):
            rid = str(e.get('registration_id')) if isinstance(e, dict) else None
            if rid not in valid or rid in seen:
                errors[i] = 'This student is not registered in the course, or appears twice.'
                continue
            seen.add(rid)
            try:
                s = Decimal(str(e.get('score')))
                if not s.is_finite() or s < 0 or s > a.weight or -s.as_tuple().exponent > 2:
                    raise InvalidOperation
            except InvalidOperation:
                errors[i] = f'A score is a number from 0 to {a.weight} with at most 2 decimal places.'
                continue
            parsed.append((valid[rid], s))
        if errors:
            return Response({'detail': 'No scores were saved: ' + next(iter(errors.values())), 'errors': errors}, status=400)
        staff, now, changed = self.staff(request), timezone.now(), 0
        with transaction.atomic():
            existing = {str(r.registration_id): r for r in a.results.all()}
            for reg, s in parsed:
                row = existing.get(str(reg.pk))
                if row is None:
                    AssessmentResult.objects.create(assessment=a, registration=reg, score=s, recorded_by=staff, recorded_at=now)
                    changed += 1
                elif row.score != s:
                    row.score, row.recorded_by, row.recorded_at = s, staff, now
                    row.save()
                    changed += 1
        if changed:
            AuditLog.record('scores_recorded', actor=request.user, resource_type='Assessment', resource_id=a.pk, count=changed)
        return Response({'saved': changed, 'assessment': assessment_payload(a)})


class ResultsView(LecturerView):
    """Final results of the lecturer's own offerings, read-only: a lecturer cannot finalize a course result."""

    def get(self, request):
        rows = (CourseResult.objects.filter(registration__offering__in=self.my_offerings(request))
                .select_related('registration__student__user', 'registration__offering__course',
                                'registration__offering__academic_period')
                .order_by('-registration__offering__academic_period__start_date', 'registration__offering__course__course_code',
                          'registration__student__student_number'))
        return Response([{
            'offering_id': str(r.registration.offering_id), 'course_code': r.registration.offering.course.course_code,
            'period': r.registration.offering.academic_period.label, 'student_number': r.registration.student.student_number,
            'full_name': r.registration.student.user.full_name, 'attempt_number': r.registration.attempt_number,
            'total_score': float(r.total_score) if r.total_score is not None else None, 'letter_grade': r.letter_grade,
            'result_status': r.result_status} for r in rows[:2000]])

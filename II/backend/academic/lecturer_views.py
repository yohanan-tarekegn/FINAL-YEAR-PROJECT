"""Lecturer pages (FR-49 to FR-52). A lecturer reaches a student only through a current assignment to the course offering.
When the assignment is removed the access ends. Only course-level predictions and course advice are shown: never semester-level
predictions, selection advice, general advice, or an external factor the student did not share."""
from django.db.models import Count, Q
from rest_framework.response import Response

from accounts.paging import paginate
from rest_framework.views import APIView

from academic.models import CourseOffering, ExternalFactor, StudentCourse
from accounts.models import AuditLog, Role
from accounts.permissions import role_required
from planning.advice import FACTOR_MARKER
from planning.models import AdviceRecord
from predictions.features import FEATURE_TEXT
from predictions.models import PredictionResult

LECTURER = [role_required(Role.LECTURER)]
PRIVATE = 'A private reason is part of this advice. The student has not shared it.'


def assigned_offerings(request):
    return CourseOffering.objects.filter(lecturer_assignments__staff__user=request.user).select_related('course', 'academic_period')


def offering_data(o, count=None):
    return {'id': str(o.pk), 'course_code': o.course.course_code, 'course_title': o.course.title, 'section': o.section,
            'period': o.academic_period.label, 'students': count}


class CoursesView(APIView):
    permission_classes = LECTURER

    def get(self, request):
        rows = assigned_offerings(request).annotate(
            n=Count('student_courses', filter=~Q(student_courses__course_status=StudentCourse.DROPPED))).order_by('-academic_period__start_date', 'course__course_code')
        return Response({'courses': [offering_data(o, o.n) for o in rows]})


def _chosen(request, offerings):
    """The offering named by ?course=, only if it is assigned to this lecturer. Otherwise None and the answer is 404."""
    raw = request.query_params.get('course')
    if not raw:
        return offerings, True
    try:
        return offerings.filter(pk=raw), offerings.filter(pk=raw).exists()
    except Exception:
        return offerings.none(), False


class StudentsView(APIView):
    permission_classes = LECTURER

    def get(self, request):
        offerings, ok = _chosen(request, assigned_offerings(request))
        if not ok:
            return Response({'detail': 'Not found.'}, status=404)
        rows = (StudentCourse.objects.filter(course_offering__in=offerings).exclude(course_status=StudentCourse.DROPPED)
                .select_related('student__user', 'course_offering__course', 'course_offering__academic_period')
                .order_by('course_offering__course__course_code', 'student__student_number'))
        return Response({'students': [{'student_id': str(r.student_id), 'student_number': r.student.student_number, 'full_name': r.student.user.full_name,
                                       'course_code': r.course_offering.course.course_code, 'section': r.course_offering.section,
                                       'period': r.course_offering.academic_period.label, 'course_status': r.course_status} for r in rows[:500]],
                         'note': 'The courses and results are as entered by each student.'})


def _shared(student, period):
    """True only when the student stated factors in that period and shared every one of them."""
    flags = list(ExternalFactor.objects.filter(student=student, academic_period=period).values_list('share_with_lecturer', flat=True))
    return bool(flags) and all(flags)


class HistoryView(APIView):
    """`?course=<offering id>&section=&student=<number or name>&risk=at_risk|not_at_risk`. Each student shown is logged (FR-52)."""
    permission_classes = LECTURER

    def get(self, request):
        offerings, ok = _chosen(request, assigned_offerings(request))
        if not ok:
            return Response({'detail': 'Not found.'}, status=404)
        q = request.query_params
        if q.get('section'):
            offerings = offerings.filter(section=q['section'][:10])
        risk = q.get('risk')
        if risk not in (None, '', 'at_risk', 'not_at_risk'):
            return Response({'detail': 'Choose at risk or not at risk.'}, status=400)
        courses = StudentCourse.objects.filter(course_offering__in=offerings).select_related('student__user', 'course_offering__course',
                                                                                              'course_offering__academic_period')
        if q.get('student'):
            term = q['student'][:80]
            courses = courses.filter(Q(student__student_number__icontains=term) | Q(student__user__full_name__icontains=term))
        by_id = {c.pk: c for c in courses}

        def who(c):
            return {'student_id': str(c.student_id), 'student_number': c.student.student_number, 'full_name': c.student.user.full_name,
                    'course_code': c.course_offering.course.course_code, 'section': c.course_offering.section, 'period': c.course_offering.academic_period.label}

        items = []
        results = PredictionResult.objects.filter(prediction_request__student_course__in=by_id, prediction_request__request_status='completed',
                                                  prediction_request__model_version__is_approved=True)
        if risk:
            results = results.filter(risk_class=risk)
        for r in results.select_related('prediction_request__model_version').prefetch_related('indicators'):
            c = by_id[r.prediction_request.student_course_id]
            shared = _shared(c.student, c.course_offering.academic_period)
            indicators = []
            for i in r.indicators.all():
                if i.is_external and not shared:
                    indicators.append({'text': 'A private reason', 'private': True})
                else:
                    indicators.append({'text': FEATURE_TEXT[i.feature_name], 'direction': i.direction, 'private': False})
            v = r.prediction_request.model_version
            items.append({'kind': 'prediction', **who(c), 'created_at': r.created_at, 'risk_class': r.risk_class,
                          'risk_probability': float(r.risk_probability) if r.risk_probability is not None else None,
                          'is_early_warning': r.is_early_warning, 'version_label': v.version_label, 'is_sample': v.is_sample,
                          'indicators': indicators, 'note': 'An estimate, not a grade.'})
        if not risk:
            for a in AdviceRecord.objects.filter(student_course__in=by_id):
                c = by_id[a.student_course_id]
                text, private = a.advice_text, False
                if a.uses_external_factor and not _shared(c.student, c.course_offering.academic_period):
                    text, private = text.split(FACTOR_MARKER)[0], True
                items.append({'kind': 'advice', **who(c), 'created_at': a.created_at, 'topic': a.topic, 'advice_text': text,
                              'rule_basis': a.rule_basis, 'private_reason': private, 'private_note': PRIVATE if private else None})
        items.sort(key=lambda x: x['created_at'], reverse=True)
        items, paging = paginate(request, items)
        for sid in {i['student_id'] for i in items}:
            AuditLog.record('lecturer_viewed_history', actor=request.user, resource_type='Student', resource_id=sid)
        return Response({'items': items, 'paging': paging, 'note': 'Course-level estimates and advice for students in your assigned courses only.'})

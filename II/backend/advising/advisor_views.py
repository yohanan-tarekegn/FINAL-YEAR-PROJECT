"""Advisor workspace. An advisor reaches only students with a current assignment to them; any other student answers 404."""
from datetime import date

from django.core.exceptions import ValidationError as DjangoValidationError
from django.db.models import Max
from django.http import Http404
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import SemesterSummary, Staff, Student
from accounts.models import AuditLog, Role
from accounts.notifications import notify
from accounts.permissions import role_required
from predictions import summary as prediction_summary
from students import records, workload
from .models import AdvisingRecommendation, AdvisingSession, AdvisorAssignment

RECOMMENDATION_TYPES = ['course_selection', 'repeated_course', 'academic_support', 'workload', 'other']
TYPE_LABELS = {'course_selection': 'Course selection', 'repeated_course': 'Repeated course', 'academic_support': 'Academic support',
               'workload': 'Workload', 'other': 'Other'}


class AdvisorView(APIView):
    permission_classes = [role_required(Role.ADVISOR)]

    def staff(self, request):
        staff = Staff.objects.filter(user=request.user).first()
        if staff is None:
            raise Http404
        return staff

    def assignments(self, request):
        today = date.today()
        qs = AdvisorAssignment.objects.filter(advisor_staff=self.staff(request), assigned_from__lte=today)
        return (qs.filter(assigned_to__isnull=True) | qs.filter(assigned_to__gte=today))

    def advisee(self, request, student_id):
        try:
            a = self.assignments(request).filter(student_id=student_id).select_related('student__user', 'student__programme').first()
        except (ValueError, DjangoValidationError):  # not a valid id: same answer as a student who is not theirs
            raise Http404
        if a is None:
            raise Http404
        return a.student


def advisee_row(s, last):
    return {'student_id': str(s.pk), 'student_number': s.student_number, 'full_name': s.user.full_name,
            'programme': s.programme.programme_code, 'admission_year': s.admission_year, 'academic_status': s.academic_status,
            'last_session': last}


class AdviseesView(AdvisorView):
    def get(self, request):
        rows = list(self.assignments(request).select_related('student__user', 'student__programme').order_by('student__student_number'))
        last = dict(AdvisingSession.objects.filter(advisor_staff=self.staff(request)).values_list('student_id').annotate(m=Max('session_datetime')))
        return Response([advisee_row(a.student, last.get(a.student_id)) for a in rows])


class DashboardView(AdvisorView):
    def get(self, request):
        rows = list(self.assignments(request).select_related('student__user', 'student__programme'))
        staff = self.staff(request)
        sessions = AdvisingSession.objects.filter(advisor_staff=staff)
        last = dict(sessions.values_list('student_id').annotate(m=Max('session_datetime')))
        never = [advisee_row(a.student, None) for a in rows if a.student_id not in last]
        # Failed courses can only be named once the approved pass mark is entered; until then the card says so.
        configured = records.pass_threshold() is not None
        failed = []
        if configured:
            for a in rows:
                n = sum(1 for c in records.progress(a.student)['courses'] if c['status'] == 'failed')
                if n:
                    failed.append({**advisee_row(a.student, last.get(a.student_id)), 'failed_courses': n})
        return Response({
            'advisees': len(rows), 'upcoming_sessions': sessions.filter(session_datetime__gte=timezone.now()).count(),
            'never_advised': never, 'pass_rule_configured': configured, 'with_failed_courses': failed})


class ProgressView(AdvisorView):
    """Official records of one advisee. No predictions here: those are shown elsewhere and kept apart."""

    def get(self, request, student_id):
        s = self.advisee(request, student_id)
        s = Student.objects.select_related('user', 'programme__department', 'curriculum_version').get(pk=s.pk)
        summaries = SemesterSummary.objects.filter(student=s).select_related('academic_period').order_by('academic_period__start_date')
        return Response({
            'student': advisee_row(s, None), 'progress': records.progress(s),
            'semesters': [{'period': x.academic_period.label, 'credits': float(x.semester_credits),
                           'semester_gpa': float(x.semester_gpa) if x.semester_gpa is not None else None,
                           'cumulative_gpa': float(x.cumulative_gpa) if x.cumulative_gpa is not None else None} for x in summaries]})


class WorkloadView(AdvisorView):
    """Workload of one advisee (FR-58)."""

    def get(self, request, student_id):
        s = self.advisee(request, student_id)
        s = Student.objects.select_related('programme__department').get(pk=s.pk)
        try:
            return Response(workload.build(s, request.query_params.get('period')))
        except (ValueError, DjangoValidationError):
            return Response({'detail': 'Choose a listed period.'}, status=400)


class PredictionsView(AdvisorView):
    """Stored, approved estimates for one advisee, kept apart from the official records."""

    def get(self, request, student_id):
        s = self.advisee(request, student_id)
        return Response(prediction_summary.build(Student.objects.select_related('programme__department').get(pk=s.pk)))


def session_payload(s):
    return {'advising_session_id': str(s.pk), 'student_id': str(s.student_id), 'student_number': s.student.student_number,
            'full_name': s.student.user.full_name, 'session_datetime': s.session_datetime, 'summary': s.summary or '',
            'recommendations': [{'recommendation_text': r.recommendation_text, 'recommendation_type': r.recommendation_type}
                                for r in s.recommendations.all()]}


def read_text(data, name, limit, required=False):
    v = data.get(name)
    v = '' if v is None else str(v).strip()
    if required and not v:
        raise ValueError(f'{name.replace("_", " ").capitalize()} is required.')
    if len(v) > limit:
        raise ValueError(f'{name.replace("_", " ").capitalize()} can have at most {limit} characters.')
    return v


def read_when(raw):
    when = parse_datetime(str(raw or ''))
    if when is None:
        raise ValueError('Enter the session date and time.')
    return timezone.make_aware(when) if timezone.is_naive(when) else when


class SessionsView(AdvisorView):
    def get(self, request):
        qs = (AdvisingSession.objects.filter(advisor_staff=self.staff(request)).select_related('student__user')
              .prefetch_related('recommendations').order_by('-session_datetime'))
        return Response([session_payload(s) for s in qs[:200]])

    def post(self, request):
        try:
            student = self.advisee(request, request.data.get('student_id'))
            s = AdvisingSession.objects.create(student=student, advisor_staff=self.staff(request),
                                               session_datetime=read_when(request.data.get('session_datetime')),
                                               summary=read_text(request.data, 'summary', 4000) or None)
        except ValueError as e:
            return Response({'detail': str(e)}, status=400)
        AuditLog.record('advising_session_created', actor=request.user, resource_type='AdvisingSession', resource_id=s.pk,
                        student=str(student.pk))
        return Response(session_payload(s), status=201)


class SessionDetailView(AdvisorView):
    def patch(self, request, session_id):
        s = AdvisingSession.objects.select_related('student__user').filter(pk=session_id, advisor_staff=self.staff(request)).first()
        if s is None:
            raise Http404
        try:
            if 'session_datetime' in request.data:
                s.session_datetime = read_when(request.data['session_datetime'])
            if 'summary' in request.data:
                s.summary = read_text(request.data, 'summary', 4000) or None
        except ValueError as e:
            return Response({'detail': str(e)}, status=400)
        s.save()
        AuditLog.record('advising_session_updated', actor=request.user, resource_type='AdvisingSession', resource_id=s.pk)
        return Response(session_payload(s))


class RecommendationsView(AdvisorView):
    def get(self, request):
        qs = (AdvisingRecommendation.objects.filter(student__advisor_assignments__in=self.assignments(request))
              .select_related('student__user').distinct().order_by('-created_at'))
        return Response({'types': [{'type': t, 'label': TYPE_LABELS[t]} for t in RECOMMENDATION_TYPES],
                         'recommendations': [{'student_number': r.student.student_number, 'full_name': r.student.user.full_name,
                                              'recommendation_text': r.recommendation_text, 'recommendation_type': r.recommendation_type,
                                              'created_at': r.created_at} for r in qs[:200]]})

    def post(self, request):
        staff = self.staff(request)
        try:
            student = self.advisee(request, request.data.get('student_id'))
            kind = request.data.get('recommendation_type')
            if kind not in RECOMMENDATION_TYPES:
                raise ValueError('Choose a recommendation type.')
            session = None
            if request.data.get('advising_session_id'):
                session = AdvisingSession.objects.filter(pk=request.data['advising_session_id'], advisor_staff=staff, student=student).first()
                if session is None:
                    raise ValueError('That session does not belong to this student.')
            r = AdvisingRecommendation.objects.create(
                student=student, advising_session=session, recommendation_type=kind, created_at=timezone.now(),
                recommendation_text=read_text(request.data, 'recommendation_text', 2000, required=True))
        except ValueError as e:
            return Response({'detail': str(e)}, status=400)
        except DjangoValidationError:
            return Response({'detail': 'Check the recommendation details and try again.'}, status=400)
        notify(student.user, 'New advice from your advisor', 'Your advisor recorded a recommendation. Open Advising to read it.', 'recommendation')
        AuditLog.record('advising_recommendation_created', actor=request.user, resource_type='AdvisingRecommendation',
                        resource_id=r.pk, student=str(student.pk), type=kind)
        return Response({'advising_recommendation_id': str(r.pk)}, status=201)

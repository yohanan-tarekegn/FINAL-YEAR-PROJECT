"""Academic advice requests (FR-33 to FR-39). Every endpoint works on the signed-in student's own records only."""
from rest_framework.response import Response

from accounts.paging import paginate
from rest_framework.views import APIView

from academic.models import AcademicPeriod, Student, StudentCourse
from accounts.models import AuditLog, Notification, Role
from accounts.notifications import notify
from accounts.permissions import role_required
from . import advice
from .models import AdviceRecord

TOPICS = [('course_risk', 'A course that may be at risk', True), ('course_choice', 'Course choice', False),
          ('repeated_course', 'Repeated courses', False), ('workload', 'Workload', False)]


def record_payload(r):
    return {'id': str(r.pk), 'topic': r.topic, 'course': r.student_course.course_offering.course.course_code if r.student_course_id else None,
            'advice_text': r.advice_text, 'rule_basis': r.rule_basis, 'uses_external_factor': r.uses_external_factor, 'rule_version': r.rule_version, 'created_at': r.created_at}


class AdviceView(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def _student(self, request):
        return Student.objects.select_related('curriculum_version__programme__department').filter(user=request.user).first()

    def get(self, request):
        student = self._student(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        period = AcademicPeriod.objects.filter(status=AcademicPeriod.OPEN).order_by('-start_date').first()
        courses = (StudentCourse.objects.filter(student=student, course_offering__academic_period=period)
                   .exclude(course_status=StudentCourse.DROPPED).select_related('course_offering__course')) if period else []
        history = AdviceRecord.objects.filter(student=student).select_related('student_course__course_offering__course')
        history, paging = paginate(request, history)
        return Response({
            'topics': [{'value': v, 'label': l, 'needs_course': n} for v, l, n in TOPICS],
            'courses': [{'student_course_id': str(c.pk), 'label': f'{c.course_offering.course.course_code}, {c.course_offering.course.title}'} for c in courses],
            'history': [record_payload(r) for r in history], 'paging': paging,
            'note': 'Advice is prepared from fixed rules and the data you entered. It is not a grade and not a prediction.'})

    def post(self, request):
        student = self._student(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        topic, course_id = request.data.get('topic'), request.data.get('student_course')
        course = None
        if course_id:
            course = StudentCourse.objects.filter(pk=course_id, student=student).select_related('course_offering__course').first() \
                if isinstance(course_id, str) and len(course_id) == 36 else None
            if course is None:
                return Response({'detail': 'Choose one of your own courses.'}, status=400)
        if topic not in AdviceRecord.TOPICS:
            return Response({'detail': 'Choose one of the listed topics.'}, status=400)
        try:
            fields = advice.prepare(student, topic, course)
        except advice.AdviceError as e:
            return Response({'detail': str(e)}, status=422)
        record = AdviceRecord.objects.create(student=student, **fields)
        notify(student, 'New advice is ready. Open Advice to read it with the reasons.', Notification.ADVICE)
        AuditLog.record('advice_created', actor=request.user, resource_type='AdviceRecord', resource_id=record.pk)
        return Response(record_payload(record), status=201)

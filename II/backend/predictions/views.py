from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student, StudentCourse
from accounts.models import Role
from accounts.permissions import role_required
from students.dashboard import advanced_features
from . import service, summary


class PredictionsView(APIView):
    """GET: the student's stored estimates. POST: ask for a new one ({kind: course|semester, student_course})."""
    permission_classes = [role_required(Role.STUDENT)]

    def _student(self, request):
        return Student.objects.select_related('curriculum_version__programme__department').filter(user=request.user).first()

    def get(self, request):
        student = self._student(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        return Response(summary.build(student))

    def post(self, request):
        student = self._student(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        if not advanced_features(student)['prediction']:  # checked on the server for every request (FR-28)
            return Response({'detail': summary.OUT_OF_SCOPE}, status=403)
        kind, course = request.data.get('kind'), None
        if kind not in ('course', 'semester'):
            return Response({'detail': 'Choose a course or the semester.'}, status=400)
        if kind == 'course':
            cid = request.data.get('student_course')
            if not isinstance(cid, str) or len(cid) != 36:
                return Response({'detail': 'Choose one of your courses.'}, status=400)
            course = (StudentCourse.objects.filter(pk=cid, student=student, course_status=StudentCourse.IN_PROGRESS)
                      .select_related('course_offering__course', 'course_offering__academic_period').first())
            if course is None:
                return Response({'detail': 'Choose a course you are taking now.'}, status=400)
        attempt = request.data.get('confirmed_attempt')
        out = service.submit(student, kind, course, attempt if isinstance(attempt, int) and not isinstance(attempt, bool) else None)
        if out.status == 'completed':
            body = {'status': 'completed', 'detail': out.detail}
            from .models import PredictionResult
            body['result'] = summary.result_payload(PredictionResult.objects.select_related(
                'prediction_request__model_version__prediction_model', 'prediction_request__academic_period',
                'prediction_request__student_course__course_offering__course').prefetch_related('indicators').get(prediction_request=out.request))
            return Response(body, status=201)
        return Response({'status': out.status, 'detail': out.detail}, status=422 if out.status == 'rejected' else 503)

from django.core.exceptions import ValidationError as DjangoValidationError
from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student
from accounts.models import Role
from accounts.permissions import role_required
from predictions import summary as prediction_summary
from . import dashboard, records, workload


class DashboardView(APIView):
    """Only the logged-in student's own data: there is no student id in the URL."""
    permission_classes = [role_required(Role.STUDENT)]

    def get(self, request):
        student = Student.objects.select_related('curriculum_version__programme__department').filter(user=request.user).first()
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        return Response(dashboard.build(student))


class StudentOnlyView(APIView):
    """Base for the records pages: each returns only the logged-in student's own data."""
    permission_classes = [role_required(Role.STUDENT)]
    build = None

    def get(self, request):
        student = (Student.objects.select_related('user', 'curriculum_version__programme__department', 'curriculum_version')
                   .filter(user=request.user).first())
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        return Response(type(self).build(student))


class ProfileView(StudentOnlyView):
    build = staticmethod(records.profile)


class ProgressView(StudentOnlyView):
    build = staticmethod(records.progress)


class ProgressDownloadView(StudentOnlyView):
    """FR-54: the student's own progress summary as a CSV file."""

    def get(self, request):
        student = Student.objects.select_related('curriculum_version').filter(user=request.user).first()
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        res = HttpResponse(records.progress_csv(student), content_type='text/csv; charset=utf-8')
        res['Content-Disposition'] = 'attachment; filename="my-progress.csv"'
        return res


class WorkloadView(StudentOnlyView):
    """Own workload for one period (`?period=<id>`; the open period by default)."""

    def get(self, request):
        student = (Student.objects.select_related('curriculum_version__programme__department').filter(user=request.user).first())
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        try:
            return Response(workload.build(student, request.query_params.get('period')))
        except (ValueError, DjangoValidationError):
            return Response({'detail': 'Choose a listed period.'}, status=400)


class PredictionsView(StudentOnlyView):
    """Stored, approved estimates only. A student cannot start a model run: none exists yet."""
    build = staticmethod(prediction_summary.build)

from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student
from accounts.models import Role
from accounts.permissions import role_required
from . import dashboard


class DashboardView(APIView):
    """Only the logged-in student's own data: there is no student id in the URL."""
    permission_classes = [role_required(Role.STUDENT)]

    def get(self, request):
        student = Student.objects.select_related('programme__department').filter(user=request.user).first()
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        return Response(dashboard.build(student))

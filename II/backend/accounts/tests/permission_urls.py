"""Test-only URLs: one endpoint per role, to prove the backend enforces roles."""
from django.urls import path
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import Role
from accounts.permissions import role_required

ROLES = [Role.STUDENT, Role.LECTURER, Role.ADVISOR, Role.HEAD, Role.ADMIN, Role.PLACEMENT]


def make_view(role):
    class RoleView(APIView):
        permission_classes = [role_required(role)]

        def get(self, request):
            return Response({'ok': role})

    return RoleView.as_view()


class DefaultView(APIView):  # no permission declared: must fall back to authenticated-only
    def get(self, request):
        return Response({'ok': True})


class StaffOrAdminView(APIView):
    permission_classes = [role_required(Role.ADMIN, Role.HEAD)]

    def get(self, request):
        return Response({'ok': True})


urlpatterns = [path(f'only-{r}/', make_view(r)) for r in ROLES] + [
    path('default/', DefaultView.as_view()),
    path('admin-or-head/', StaffOrAdminView.as_view()),
]

from django.contrib.auth import login, logout
from django.middleware.csrf import get_token
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from rest_framework import serializers, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from . import throttle
from .models import AccountStatus, AuditLog, User

BACKEND = 'django.contrib.auth.backends.ModelBackend'

INACTIVE_MESSAGES = {
    AccountStatus.SUSPENDED: 'This account is suspended. Contact an administrator.',
    AccountStatus.DEACTIVATED: 'This account is deactivated. Contact an administrator.',
    AccountStatus.LOCKED: 'This account is locked. Contact an administrator.',
}


def user_payload(user):
    """Shape expected by the front end (see II/frontend/src/mocks/users.js)."""
    return {
        'user_id': str(user.user_id),
        'full_name': user.full_name,
        'username': user.username,
        'role': user.role_name,
        'unread_notifications': 0,  # notifications are a later phase
    }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=80)
    password = serializers.CharField(max_length=256, trim_whitespace=False)


class CsrfView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def get(self, request):
        get_token(request)  # makes Django set the csrftoken cookie
        return Response({'detail': 'CSRF cookie set.'})


@method_decorator(csrf_protect, name='dispatch')
class LoginView(APIView):
    authentication_classes = []  # CSRF is enforced by csrf_protect even for anonymous callers
    permission_classes = [AllowAny]

    def post(self, request):
        form = LoginSerializer(data=request.data)
        if not form.is_valid():
            return Response({'detail': 'Enter your username and password.'}, status=status.HTTP_400_BAD_REQUEST)
        username, password = form.validated_data['username'], form.validated_data['password']

        if throttle.is_blocked(username):
            user = User.objects.filter(username=username).first()
            AuditLog.record('login_blocked', actor=user, resource_id=user and user.user_id, reason='rate_limited')
            return Response({'detail': 'Too many failed attempts. Try again later.'}, status=status.HTTP_429_TOO_MANY_REQUESTS)

        user = User.objects.filter(username=username).first()
        if user is None:
            User().set_password(password)  # keep timing similar for unknown usernames
        if user is None or not user.check_password(password):
            throttle.record_failure(username)
            AuditLog.record('login_failed', actor=user, resource_id=user and user.user_id, reason='invalid_credentials')
            return Response({'detail': 'Incorrect username or password.'}, status=status.HTTP_401_UNAUTHORIZED)

        if not user.is_active:
            AuditLog.record('login_failed', actor=user, resource_id=user.user_id, reason='account_' + user.account_status)
            return Response({'detail': INACTIVE_MESSAGES[user.account_status]}, status=status.HTTP_403_FORBIDDEN)

        if user.role_name is None:
            AuditLog.record('login_failed', actor=user, resource_id=user.user_id, reason='no_role')
            return Response({'detail': 'This account has no role. Contact an administrator.'}, status=status.HTTP_403_FORBIDDEN)

        throttle.reset(username)
        login(request, user, backend=BACKEND)
        AuditLog.record('login_success', actor=user, resource_id=user.user_id)
        return Response(user_payload(user))


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        AuditLog.record('logout', actor=request.user, resource_id=request.user.user_id)
        logout(request)
        return Response(status=status.HTTP_204_NO_CONTENT)


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(user_payload(request.user))

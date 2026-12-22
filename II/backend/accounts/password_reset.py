"""Password reset with Django's time-limited tokens (FR-08, section 4.2). A reset link is sent only to the address on the
account. Requests always get the same answer, so the form cannot be used to find out which addresses have accounts."""
from django.conf import settings
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.tokens import default_token_generator
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.utils.decorators import method_decorator
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.views.decorators.csrf import csrf_protect
from rest_framework import serializers, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from . import throttle
from .models import AuditLog, User

GENERIC = 'If an active account uses that email address, a reset link has been sent to it.'
BAD_LINK = 'This reset link is invalid or has expired. Request a new one.'


def send_reset_email(user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    link = f'{settings.FRONTEND_URL.rstrip("/")}/reset-password?uid={uid}&token={token}'
    minutes = settings.PASSWORD_RESET_TIMEOUT // 60
    send_mail(
        'Reset your password',
        f'Hello {user.full_name},\n\nUse this link to choose a new password. It works once and expires in {minutes} minutes:\n\n{link}\n\n'
        'If you did not ask for this, ignore this message. Your password stays the same.',
        settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)


class RequestSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=254)


@method_decorator(csrf_protect, name='dispatch')
class PasswordResetRequestView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        form = RequestSerializer(data=request.data)
        if not form.is_valid():
            return Response({'detail': 'Enter a valid email address.'}, status=status.HTTP_400_BAD_REQUEST)
        email = form.validated_data['email']
        if throttle.over_limit('reset-request', email, settings.RESET_MAX_REQUESTS):
            return Response({'detail': 'Too many requests. Try again later.'}, status=status.HTTP_429_TOO_MANY_REQUESTS)
        throttle.hit('reset-request', email, settings.RESET_WINDOW_SECONDS)
        user = User.objects.filter(email__iexact=email).first()
        if user is not None and user.is_active and user.role_name:
            try:
                send_reset_email(user)
                AuditLog.record('password_reset_requested', actor=user, resource_type='User', resource_id=user.user_id)
            except Exception:  # a mail failure must not reveal anything or crash the form
                AuditLog.record('password_reset_failed', actor=user, resource_type='User', resource_id=user.user_id, reason='email_not_sent')
        return Response({'detail': GENERIC})


class ConfirmSerializer(serializers.Serializer):
    uid = serializers.CharField(max_length=64)
    token = serializers.CharField(max_length=128)
    password = serializers.CharField(max_length=256, trim_whitespace=False)


@method_decorator(csrf_protect, name='dispatch')
class PasswordResetConfirmView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        form = ConfirmSerializer(data=request.data)
        if not form.is_valid():
            return Response({'detail': BAD_LINK}, status=status.HTTP_400_BAD_REQUEST)
        uid, token, password = (form.validated_data[k] for k in ('uid', 'token', 'password'))
        if throttle.over_limit('reset-confirm', uid, settings.RESET_MAX_REQUESTS * 2):
            return Response({'detail': 'Too many attempts. Try again later.'}, status=status.HTTP_429_TOO_MANY_REQUESTS)
        throttle.hit('reset-confirm', uid, settings.RESET_WINDOW_SECONDS)
        user = None
        try:
            user = User.objects.filter(pk=force_str(urlsafe_base64_decode(uid))).first()
        except (ValueError, TypeError, OverflowError, ValidationError, UnicodeDecodeError):
            user = None
        if user is None or not user.is_active or not default_token_generator.check_token(user, token):
            return Response({'detail': BAD_LINK}, status=status.HTTP_400_BAD_REQUEST)
        try:
            validate_password(password, user)
        except ValidationError as e:
            return Response({'detail': ' '.join(e.messages)}, status=status.HTTP_400_BAD_REQUEST)
        user.set_password(password)  # the token stops working because the password hash changed
        user.save(update_fields=['password'])
        throttle.reset(user.username)  # a locked-out user can sign in with the new password
        AuditLog.record('password_changed', actor=user, resource_type='User', resource_id=user.user_id, via='reset_link')
        return Response({'detail': 'Your password has been changed. You can sign in now.'})

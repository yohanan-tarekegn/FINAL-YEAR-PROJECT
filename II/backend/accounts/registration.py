"""Student registration with email verification (FR-01, FR-02). Staff accounts are made at setup, not here.

Before the account is created the student must accept a notice that says what lecturers can see; the time of acceptance is
stored on the student record (`visibility_accepted_at`)."""
from django.conf import settings
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.db import IntegrityError
from django.utils.decorators import method_decorator
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.views.decorators.csrf import csrf_protect
from rest_framework import serializers, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student
from . import services, throttle
from .models import AccountStatus, AuditLog, User

CURRENT_YEAR_SLACK = 1
NOTICE = {
    'title': 'What lecturers can see',
    'items': [
        'A lecturer of a course you are enrolled in can see your predictions, risk indicators and advice for that course only.',
        'A lecturer never sees your semester-level predictions or your selection advice.',
        'A lecturer sees an external factor (such as illness or family) only if you chose to share it. If you do not share it, '
        'the lecturer sees only that a private reason exists.',
        'Each time a lecturer opens your history, the access is recorded.',
        'The registrar and the department head cannot see your results, predictions, advice or external factors.',
        'You can view, correct and delete everything you enter.',
    ],
}
GENERIC = 'If this address can be registered, a verification link has been sent to it. Open the link to activate your account.'
BAD_LINK = 'This verification link is invalid or has expired. Request a new one.'


class EmailVerificationTokenGenerator(PasswordResetTokenGenerator):
    """Like the password reset token, but it also stops working once the account is no longer unverified."""
    key_salt = 'accounts.EmailVerificationTokenGenerator'

    def _make_hash_value(self, user, timestamp):
        return f'{user.pk}{user.account_status}{user.password}{timestamp}'


verification_token = EmailVerificationTokenGenerator()


def send_verification_email(user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    link = f'{settings.FRONTEND_URL.rstrip("/")}/verify-email?uid={uid}&token={verification_token.make_token(user)}'
    hours = settings.PASSWORD_RESET_TIMEOUT // 3600 or 1
    send_mail(
        'Verify your email address',
        f'Hello {user.full_name},\n\nOpen this link to activate your account. It expires in {hours} hour(s):\n\n{link}\n\n'
        'If you did not register, ignore this message.',
        settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)


def email_allowed(email):
    domains = getattr(settings, 'ALLOWED_REGISTRATION_EMAIL_DOMAINS', [])
    return not domains or email.rsplit('@', 1)[-1].lower() in domains


class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=254)
    full_name = serializers.CharField(max_length=150)
    password = serializers.CharField(max_length=256, trim_whitespace=False)
    student_number = serializers.RegexField(r'^[A-Za-z0-9/\-]{3,40}$', max_length=40,
                                            error_messages={'invalid': 'Enter a student number of letters, digits, / or -.'})
    admission_year = serializers.IntegerField(min_value=1990)
    study_stage = serializers.ChoiceField(choices=[c for c, _ in Student.STUDY_STAGES])
    accept_visibility = serializers.BooleanField()

    def validate_email(self, value):
        value = value.strip().lower()
        if not email_allowed(value):
            raise serializers.ValidationError('Use your university email address.')
        return value

    def validate_full_name(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Enter your full name.')
        return value

    def validate_admission_year(self, value):
        from datetime import date
        if value > date.today().year + CURRENT_YEAR_SLACK:
            raise serializers.ValidationError('Enter a valid admission year.')
        return value

    def validate_accept_visibility(self, value):
        if value is not True:
            raise serializers.ValidationError('You must read and accept the notice about what lecturers can see.')
        return value

    def validate(self, data):
        try:
            validate_password(data['password'], User(email=data['email'], full_name=data['full_name']))
        except ValidationError as e:
            raise serializers.ValidationError({'password': list(e.messages)})
        return data


class NoticeView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({**NOTICE, 'study_stages': [{'value': v, 'label': l} for v, l in Student.STUDY_STAGES]})


def _try_send(user):
    try:
        send_verification_email(user)
    except Exception:  # a mail failure must not reveal anything or crash the form; the student can ask again
        AuditLog.record('verification_email_failed', actor=user, resource_id=user.user_id)


@method_decorator(csrf_protect, name='dispatch')
class RegisterView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        form = RegisterSerializer(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        if throttle.over_limit('register', d['email'], settings.RESET_MAX_REQUESTS):
            return Response({'detail': 'Too many requests. Try again later.'}, status=status.HTTP_429_TOO_MANY_REQUESTS)
        throttle.hit('register', d['email'], settings.RESET_WINDOW_SECONDS)

        existing = User.objects.filter(email=d['email']).first()
        if existing is not None:
            if existing.account_status == AccountStatus.UNVERIFIED:
                _try_send(existing)  # same answer as a new registration; nothing about the account is revealed
            return Response({'detail': GENERIC}, status=status.HTTP_201_CREATED)
        if Student.objects.filter(student_number__iexact=d['student_number']).exists():
            return Response({'detail': 'This student number is already registered.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            user = services.create_student_account(
                d['email'], d['full_name'], d['password'], d['student_number'], d['admission_year'], d['study_stage'])
        except IntegrityError:
            return Response({'detail': 'This student number is already registered.'}, status=status.HTTP_400_BAD_REQUEST)
        _try_send(user)
        return Response({'detail': GENERIC}, status=status.HTTP_201_CREATED)


class ResendSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=254)


@method_decorator(csrf_protect, name='dispatch')
class ResendVerificationView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        form = ResendSerializer(data=request.data)
        if not form.is_valid():
            return Response({'detail': 'Enter a valid email address.'}, status=status.HTTP_400_BAD_REQUEST)
        email = form.validated_data['email'].strip().lower()
        if throttle.over_limit('register', email, settings.RESET_MAX_REQUESTS):
            return Response({'detail': 'Too many requests. Try again later.'}, status=status.HTTP_429_TOO_MANY_REQUESTS)
        throttle.hit('register', email, settings.RESET_WINDOW_SECONDS)
        user = User.objects.filter(email=email, account_status=AccountStatus.UNVERIFIED).first()
        if user is not None:
            _try_send(user)
        return Response({'detail': GENERIC})


class VerifySerializer(serializers.Serializer):
    uid = serializers.CharField(max_length=64)
    token = serializers.CharField(max_length=128)


@method_decorator(csrf_protect, name='dispatch')
class VerifyEmailView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        form = VerifySerializer(data=request.data)
        if not form.is_valid():
            return Response({'detail': BAD_LINK}, status=status.HTTP_400_BAD_REQUEST)
        uid, token = form.validated_data['uid'], form.validated_data['token']
        if throttle.over_limit('verify', uid, settings.RESET_MAX_REQUESTS * 2):
            return Response({'detail': 'Too many attempts. Try again later.'}, status=status.HTTP_429_TOO_MANY_REQUESTS)
        throttle.hit('verify', uid, settings.RESET_WINDOW_SECONDS)
        try:
            user = User.objects.filter(pk=force_str(urlsafe_base64_decode(uid))).first()
        except (ValueError, TypeError, OverflowError, ValidationError, UnicodeDecodeError):
            user = None
        if user is None or user.account_status != AccountStatus.UNVERIFIED or not verification_token.check_token(user, token):
            return Response({'detail': BAD_LINK}, status=status.HTTP_400_BAD_REQUEST)
        user.account_status = AccountStatus.ACTIVE
        user.save(update_fields=['account_status'])
        AuditLog.record('email_verified', actor=user, resource_id=user.user_id)
        return Response({'detail': 'Your email address is verified. You can sign in now.'})

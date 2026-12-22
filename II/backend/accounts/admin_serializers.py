from datetime import date

from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from academic.models import CurriculumVersion, Department, Programme, Staff, Student
from .models import Role, User
from .services import DEPARTMENT_ROLES, kind_of

ROLE_CHOICES = [Role.STUDENT, Role.LECTURER, Role.ADVISOR, Role.HEAD, Role.ADMIN, Role.PLACEMENT]
SETTABLE_STATUSES = ['active', 'suspended', 'deactivated']  # 'locked' is set by the system only


class AccountSerializer(serializers.Serializer):
    """Validates create (all fields) and edit (partial) requests."""

    full_name = serializers.CharField(max_length=150)
    username = serializers.RegexField(r'^[\w.@+-]+$', max_length=80,
                                      error_messages={'invalid': 'Use letters, digits and . _ @ + - only.'})
    email = serializers.EmailField(max_length=254)
    role = serializers.ChoiceField(ROLE_CHOICES)
    password = serializers.CharField(write_only=True, max_length=128, trim_whitespace=False)
    department_code = serializers.CharField(max_length=20, allow_null=True, required=False)
    programme_code = serializers.CharField(max_length=30, required=False)
    student_number = serializers.CharField(max_length=40, required=False)
    admission_year = serializers.IntegerField(min_value=1990, required=False)
    staff_number = serializers.CharField(max_length=40, required=False)
    curriculum_version_id = serializers.UUIDField(allow_null=True, required=False)
    account_status = serializers.ChoiceField(SETTABLE_STATUSES, required=False)

    def __init__(self, *args, target=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.target = target  # the account being edited, if any

    def _taken(self, model, field, value, lookup='exact'):
        qs = model.objects.filter(**{f'{field}__{lookup}': value})
        if self.target is not None:
            qs = qs.exclude(user=self.target) if model is not User else qs.exclude(pk=self.target.pk)
        return qs.exists()

    def validate_username(self, value):
        if self.target is not None and value != self.target.username:
            raise serializers.ValidationError('A username cannot be changed after the account is created.')
        if self.target is None and User.objects.filter(username=value).exists():
            raise serializers.ValidationError('That username is already in use. Choose another.')
        return value

    def validate_email(self, value):
        if self._taken(User, 'email', value, 'iexact'):
            raise serializers.ValidationError('That email address is already in use.')
        return value

    def validate_admission_year(self, value):
        if value > date.today().year + 1:
            raise serializers.ValidationError('Enter a valid admission year.')
        return value

    def _check_curriculum(self, attrs, errors):
        """A student's curriculum version must belong to the student's programme (FR-14)."""
        stored = self.target.student_profile if self.target else None
        programme = attrs.get('programme_code') or (stored.programme.programme_code if stored else None)
        if 'curriculum_version_id' not in attrs:
            if stored and stored.curriculum_version_id and 'programme_code' in attrs \
                    and attrs['programme_code'] != stored.programme.programme_code:
                attrs['curriculum_version_id'] = None  # the old version belonged to the old programme
            return
        if attrs['curriculum_version_id'] is not None:
            version = CurriculumVersion.objects.filter(pk=attrs['curriculum_version_id']).select_related('programme').first()
            if version is None or version.programme.programme_code != programme:
                errors['curriculum_version_id'] = "Choose a curriculum version of the student's programme."

    def validate(self, attrs):
        creating = self.target is None
        if creating:
            required = ['full_name', 'username', 'email', 'role', 'password']
            missing = [f for f in required if f not in attrs]
            if missing:
                raise serializers.ValidationError({f: 'This field is required.' for f in missing})
            candidate = User(username=attrs['username'], email=attrs['email'], full_name=attrs['full_name'])
            try:
                validate_password(attrs['password'], candidate)
            except DjangoValidationError as e:
                raise serializers.ValidationError({'password': list(e.messages)})

        role = attrs.get('role', self.target.role_name if self.target else None)
        if not creating and 'role' in attrs and kind_of(attrs['role']) != kind_of(self.target.role_name):
            raise serializers.ValidationError({'role': 'An account cannot be switched between student and staff roles.'})

        errors = {}
        if kind_of(role) == 'student':
            if creating:
                for f in ('programme_code', 'student_number', 'admission_year'):
                    if f not in attrs:
                        errors[f] = 'This field is required for a student.'
            if 'programme_code' in attrs and not Programme.objects.filter(programme_code=attrs['programme_code']).exists():
                errors['programme_code'] = 'Choose an existing programme.'
            if 'student_number' in attrs and self._taken(Student, 'student_number', attrs['student_number']):
                errors['student_number'] = 'That student number is already in use.'
            self._check_curriculum(attrs, errors)
            for f in ('department_code', 'staff_number'):
                attrs.pop(f, None)
        else:
            if creating and 'staff_number' not in attrs:
                errors['staff_number'] = 'This field is required for staff.'
            if 'staff_number' in attrs and self._taken(Staff, 'staff_number', attrs['staff_number']):
                errors['staff_number'] = 'That staff number is already in use.'
            if role in DEPARTMENT_ROLES and (creating or 'department_code' in attrs or 'role' in attrs):
                code = attrs.get('department_code') if 'department_code' in attrs else (
                    self.target.staff_profile.department.department_code
                    if self.target and self.target.staff_profile.department else None)
                if not code:
                    errors['department_code'] = 'Choose a department for this role.'
                attrs.setdefault('department_code', code)
            elif role not in DEPARTMENT_ROLES:
                attrs['department_code'] = None  # administrators and placement staff are university-wide
            code = attrs.get('department_code')
            if code and not Department.objects.filter(department_code=code).exists():
                errors['department_code'] = 'Choose an existing department.'
            for f in ('programme_code', 'student_number', 'admission_year', 'curriculum_version_id'):
                attrs.pop(f, None)
        if errors:
            raise serializers.ValidationError(errors)
        return attrs

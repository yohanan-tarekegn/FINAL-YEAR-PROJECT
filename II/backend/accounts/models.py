import uuid

from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.db import models


class AccountStatus(models.TextChoices):
    UNVERIFIED = 'unverified', 'Unverified'
    ACTIVE = 'active', 'Active'
    SUSPENDED = 'suspended', 'Suspended'


class UserManager(BaseUserManager):
    def create_user(self, email, full_name, password=None, **extra):
        if not email:
            raise ValueError('An email address is required.')
        user = self.model(email=email.strip().lower(), full_name=full_name, **extra)
        user.set_password(password)
        user.save(using=self._db)
        return user


class User(AbstractBaseUser):
    """Table 4.6: User. The email address is the login name (FR-01)."""

    user_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    full_name = models.CharField(max_length=150)
    email = models.EmailField(max_length=254, unique=True)
    password = models.CharField(max_length=255, db_column='password_hash')
    account_status = models.CharField(max_length=20, choices=AccountStatus.choices, default=AccountStatus.UNVERIFIED)
    created_at = models.DateTimeField(auto_now_add=True)
    last_login = None  # not in the data dictionary

    objects = UserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['full_name']

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        super().save(*args, **kwargs)

    @property
    def is_active(self):
        return self.account_status == AccountStatus.ACTIVE

    @property
    def role_names(self):
        """A person may hold several roles (UserRole); the list is cached per object."""
        if not hasattr(self, '_role_names'):
            self._role_names = sorted(a.role.role_name for a in self.role_assignments.select_related('role'))
        return self._role_names

    @property
    def role_name(self):
        """The role the workspace opens with: the first held role in ROLE_ORDER."""
        names = self.role_names
        return next((r for r in Role.ORDER if r in names), None)

    def has_role(self, *roles):
        return any(r in self.role_names for r in roles)

    def __str__(self):
        return self.email


class Role(models.Model):
    """Table 4.6: Role. The four rows are created by a data migration."""

    STUDENT, REGISTRAR, LECTURER, HEAD = 'student', 'registrar', 'lecturer', 'head'  # HEAD is the "department head" role
    ORDER = [STUDENT, LECTURER, HEAD, REGISTRAR]

    role_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role_name = models.CharField(max_length=60, unique=True)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.role_name


class UserRole(models.Model):
    """Table 4.6: UserRole. The primary key is the pair (user, role)."""

    pk = models.CompositePrimaryKey('user', 'role')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='role_assignments')
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name='assignments')
    assigned_at = models.DateTimeField(auto_now_add=True)


class AuditLog(models.Model):
    """Table 4.13: AuditLog. Append-only. It holds who did what to which record, never the content of the record."""

    audit_log_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    action = models.CharField(max_length=100)
    entity_type = models.CharField(max_length=80)
    entity_id = models.UUIDField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self._state.adding:
            raise PermissionError('Audit log entries cannot be changed.')
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise PermissionError('Audit log entries cannot be deleted.')

    @classmethod
    def record(cls, action, actor=None, resource_type='User', resource_id=None, **_details):
        """`_details` is accepted so callers can describe the action, but it is not stored: v6 keeps no free-form context
        (external factors and similar must never reach a log)."""
        return cls.objects.create(user=actor, action=action, entity_type=resource_type, entity_id=resource_id)


class SystemConfiguration(models.Model):
    """Table 4.9: non-secret, configurable academic settings (NFR-30)."""

    PASS_GRADE_POINTS = 'minimum_pass_grade_points'  # unset until the approved grading rule is supplied

    configuration_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    configuration_key = models.CharField(max_length=100, unique=True)
    configuration_value = models.TextField()
    updated_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    updated_at = models.DateTimeField(auto_now=True)


class Notification(models.Model):
    """Table 4.13: an in-application message for one student (FR-72, FR-73). Types: warning, advice, schedule, reminder.
    A message never contains an external factor or a prediction value."""

    WARNING, ADVICE, SCHEDULE, REMINDER = 'warning', 'advice', 'schedule', 'reminder'
    notification_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey('academic.Student', on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=20)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

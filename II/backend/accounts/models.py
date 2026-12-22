import uuid

from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.db import models


class AccountStatus(models.TextChoices):
    ACTIVE = 'active', 'Active'
    SUSPENDED = 'suspended', 'Suspended'
    DEACTIVATED = 'deactivated', 'Deactivated'
    LOCKED = 'locked', 'Locked'


class UserManager(BaseUserManager):
    def create_user(self, username, email, full_name, password=None, **extra):
        if not username:
            raise ValueError('A username is required.')
        user = self.model(username=username, email=self.normalize_email(email), full_name=full_name, **extra)
        user.set_password(password)
        user.save(using=self._db)
        return user


class User(AbstractBaseUser):
    """Table 4.2: User."""

    user_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    username = models.CharField(max_length=80, unique=True)
    full_name = models.CharField(max_length=150)
    email = models.EmailField(max_length=254, unique=True)
    password = models.CharField(max_length=255, db_column='password_hash')
    account_status = models.CharField(max_length=20, choices=AccountStatus.choices, default=AccountStatus.ACTIVE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_login = None  # not in the data dictionary

    objects = UserManager()
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'full_name']

    @property
    def is_active(self):
        return self.account_status == AccountStatus.ACTIVE

    @property
    def role_name(self):
        """Phase 1: one role per account. Returns the earliest assigned role, or None."""
        if not hasattr(self, '_role_name'):
            assignments = sorted(self.role_assignments.all(), key=lambda a: a.assigned_at)
            self._role_name = assignments[0].role.role_name if assignments else None
        return self._role_name

    def __str__(self):
        return self.username


class Role(models.Model):
    """Table 4.2: Role. The six rows are created by a data migration."""

    ADMIN, STUDENT, LECTURER, ADVISOR, HEAD, PLACEMENT = 'admin', 'student', 'lecturer', 'advisor', 'head', 'placement'

    role_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role_name = models.CharField(max_length=60, unique=True)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.role_name


class UserRole(models.Model):
    """Table 4.2: UserRole."""

    user_role_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='role_assignments')
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name='assignments')
    assigned_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    assigned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['user', 'role'], name='unique_user_role')]


class AuditLog(models.Model):
    """Table 4.3 (system tables): AuditLog. Append-only."""

    audit_log_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    actor_user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    action = models.CharField(max_length=100)
    resource_type = models.CharField(max_length=80)
    resource_id = models.UUIDField(null=True, blank=True)
    occurred_at = models.DateTimeField(auto_now_add=True)
    context_summary = models.JSONField(null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self._state.adding:
            raise PermissionError('Audit log entries cannot be changed.')
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise PermissionError('Audit log entries cannot be deleted.')

    @classmethod
    def record(cls, action, actor=None, resource_type='User', resource_id=None, **context):
        return cls.objects.create(
            actor_user=actor, action=action, resource_type=resource_type,
            resource_id=resource_id, context_summary=context or None,
        )


class SystemConfiguration(models.Model):
    """Table 4.9: non-secret, configurable academic settings (NFR-30)."""

    PASS_GRADE_POINTS = 'minimum_pass_grade_points'  # unset until the approved grading rule is supplied

    configuration_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    configuration_key = models.CharField(max_length=100, unique=True)
    configuration_value = models.TextField()
    updated_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    updated_at = models.DateTimeField(auto_now=True)


class Notification(models.Model):
    """Table 4.9: an in-application message for one recipient (FR-86 to FR-90)."""

    notification_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=140)
    message = models.TextField()
    notification_type = models.CharField(max_length=40)
    read_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

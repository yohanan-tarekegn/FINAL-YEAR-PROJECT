"""Account creation. Views, the staff setup command and the seed command all go through here."""
from django.db import transaction
from django.utils import timezone

from academic.models import Department, Staff, Student
from .models import AccountStatus, AuditLog, Role, User, UserRole

STAFF_TYPES = {Role.LECTURER: 'Lecturer', Role.HEAD: 'Department Head', Role.REGISTRAR: 'Registrar'}
DEPARTMENT_ROLES = {Role.LECTURER, Role.HEAD}  # a registrar belongs to no department (Table 4.6)


def add_role(user, role_name, actor=None):
    UserRole.objects.get_or_create(user=user, role=Role.objects.get(role_name=role_name))
    user.__dict__.pop('_role_names', None)
    AuditLog.record('role_assigned', actor=actor, resource_id=user.user_id)


@transaction.atomic
def create_student_account(email, full_name, password, student_number, admission_year, study_stage, accepted_at=None,
                           status=AccountStatus.UNVERIFIED):
    """A student registers herself or himself. The account stays unverified until the email link is used (FR-01)."""
    user = User.objects.create_user(email=email, full_name=full_name, password=password, account_status=status)
    UserRole.objects.create(user=user, role=Role.objects.get(role_name=Role.STUDENT))
    Student.objects.create(user=user, student_number=student_number, admission_year=admission_year, study_stage=study_stage,
                           visibility_accepted_at=accepted_at or timezone.now())
    AuditLog.record('student_registered', actor=user, resource_id=user.user_id)
    return user


@transaction.atomic
def create_staff_account(email, full_name, role_name, password=None, department_code=None, staff_number=None, actor=None):
    """Staff accounts are made at setup, not by self-registration (FR-01). They are active at once; the setup command
    sends no password, so the person sets one with the password reset link."""
    if role_name not in STAFF_TYPES:
        raise ValueError('Role must be one of: ' + ', '.join(STAFF_TYPES))
    department = None
    if role_name in DEPARTMENT_ROLES:
        if not department_code:
            raise ValueError('A lecturer or department head needs a department code.')
        department = Department.objects.get(department_code=department_code)
    user = User.objects.create_user(email=email, full_name=full_name, password=password, account_status=AccountStatus.ACTIVE)
    UserRole.objects.create(user=user, role=Role.objects.get(role_name=role_name))
    Staff.objects.create(user=user, department=department, staff_type=STAFF_TYPES[role_name],
                         staff_number=staff_number or f'STAFF-{str(user.user_id)[:8]}')
    AuditLog.record('staff_account_created', actor=actor, resource_id=user.user_id)
    return user

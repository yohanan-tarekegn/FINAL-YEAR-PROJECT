"""Account creation and changes. Views and the seed command both go through here."""
from django.db import transaction

from academic.models import Department, Programme, Staff, Student
from .models import AuditLog, Role, User, UserRole

STAFF_TYPES = {
    Role.LECTURER: 'Lecturer', Role.ADVISOR: 'Academic Advisor', Role.HEAD: 'Department Head',
    Role.ADMIN: 'System Administrator', Role.PLACEMENT: 'Placement Personnel',
}
DEPARTMENT_ROLES = {Role.LECTURER, Role.ADVISOR, Role.HEAD}  # must belong to a department


def kind_of(role_name):
    return 'student' if role_name == Role.STUDENT else 'staff'


def _assign_role(user, role_name, actor):
    user.role_assignments.all().delete()
    UserRole.objects.create(user=user, role=Role.objects.get(role_name=role_name), assigned_by=actor)
    user.__dict__.pop('_role_name', None)


@transaction.atomic
def create_account(actor, data):
    """`data` is already validated. Creates the user, role and student/staff profile together."""
    role = data['role']
    user = User.objects.create_user(
        username=data['username'], email=data['email'], full_name=data['full_name'], password=data['password'])
    _assign_role(user, role, actor)
    if role == Role.STUDENT:
        Student.objects.create(
            user=user, student_number=data['student_number'], admission_year=data['admission_year'],
            academic_status='Active', programme=Programme.objects.get(programme_code=data['programme_code']),
            curriculum_version_id=data.get('curriculum_version_id'))
    else:
        code = data.get('department_code')
        Staff.objects.create(
            user=user, staff_number=data['staff_number'], staff_type=STAFF_TYPES[role],
            department=Department.objects.get(department_code=code) if code else None)
    AuditLog.record('account_created', actor=actor, resource_id=user.user_id, role=role)
    return user


@transaction.atomic
def update_account(actor, user, data):
    """`data` is already validated and holds only the fields to change."""
    old_role, old_status = user.role_name, user.account_status
    changed = []

    for field in ('full_name', 'email'):
        if field in data and data[field] != getattr(user, field):
            setattr(user, field, data[field])
            changed.append(field)
    if 'account_status' in data and data['account_status'] != old_status:
        user.account_status = data['account_status']
    user.save()

    if old_role == Role.STUDENT:
        student = user.student_profile
        for field in ('student_number', 'admission_year'):
            if field in data and data[field] != getattr(student, field):
                setattr(student, field, data[field])
                changed.append(field)
        if 'programme_code' in data and data['programme_code'] != student.programme.programme_code:
            student.programme = Programme.objects.get(programme_code=data['programme_code'])
            changed.append('programme')
        if 'curriculum_version_id' in data and data['curriculum_version_id'] != student.curriculum_version_id:
            student.curriculum_version_id = data['curriculum_version_id']
            changed.append('curriculum_version')
        student.save()
    else:
        staff = user.staff_profile
        if 'staff_number' in data and data['staff_number'] != staff.staff_number:
            staff.staff_number = data['staff_number']
            changed.append('staff_number')
        if 'department_code' in data:
            code = data['department_code']
            if code != (staff.department.department_code if staff.department else None):
                staff.department = Department.objects.get(department_code=code) if code else None
                changed.append('department')
        new_role = data.get('role', old_role)
        if new_role != old_role:
            staff.staff_type = STAFF_TYPES[new_role]
        staff.save()

    new_role = data.get('role', old_role)
    if new_role != old_role:
        _assign_role(user, new_role, actor)
        AuditLog.record('account_role_changed', actor=actor, resource_id=user.user_id,
                        **{'from': old_role, 'to': new_role})
    if user.account_status != old_status:
        AuditLog.record('account_status_changed', actor=actor, resource_id=user.user_id,
                        **{'from': old_status, 'to': user.account_status})
    if changed:
        AuditLog.record('account_updated', actor=actor, resource_id=user.user_id, fields=changed)
    return user

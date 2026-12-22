from django.db.models import OuterRef, Subquery
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import CurriculumVersion, Department, Programme
from . import services
from .audit_labels import ACCOUNT_ACTIONS, label_for
from .admin_serializers import AccountSerializer
from .models import AccountStatus, AuditLog, Role, User
from .permissions import role_required

ACTION_LABELS = {a: label_for(a) for a in ACCOUNT_ACTIONS}


def last_import():
    # There is no import table in the data dictionary, so the latest import comes from the audit log.
    entry = AuditLog.objects.filter(action='data_import').order_by('-occurred_at').first()
    if entry is None:
        return None
    c = entry.context_summary or {}
    return {'file_name': c.get('file_name'), 'imported_at': entry.occurred_at,
            'accepted': c.get('accepted', 0), 'rejected': c.get('rejected', 0)}


def account_payload(user, last_login=None):
    """Tolerates an account whose student/staff profile is missing (shown without department)."""
    department = programme_code = None
    numbers = {}
    if user.role_name == Role.STUDENT:
        profile = getattr(user, 'student_profile', None)
        if profile:
            department, programme_code = profile.programme.department, profile.programme.programme_code
            numbers = {'student_number': profile.student_number, 'admission_year': profile.admission_year,
                       'curriculum_version_id': str(profile.curriculum_version_id) if profile.curriculum_version_id else None}
    else:
        profile = getattr(user, 'staff_profile', None)
        if profile:
            department = profile.department
            numbers = {'staff_number': profile.staff_number}
    return {
        'user_id': str(user.user_id), 'full_name': user.full_name, 'username': user.username, 'email': user.email,
        'role': user.role_name, 'account_status': user.account_status, 'last_login': last_login,
        'department': department.department_name if department else None,
        'department_code': department.department_code if department else None,
        'programme_code': programme_code, **numbers,
    }


class AdminOnly(APIView):
    permission_classes = [role_required(Role.ADMIN)]


class AccountListView(AdminOnly):
    def get(self, request):
        last_login = AuditLog.objects.filter(actor_user=OuterRef('pk'), action='login_success') \
            .order_by('-occurred_at').values('occurred_at')[:1]
        users = (User.objects.annotate(last_login_at=Subquery(last_login))
                 .prefetch_related('role_assignments__role')
                 .select_related('student_profile__programme__department', 'staff_profile__department')
                 .order_by('full_name'))
        accounts = [account_payload(u, u.last_login_at) for u in users if u.role_name]

        recent = list(AuditLog.objects.filter(action__in=ACTION_LABELS).select_related('actor_user')
                      .order_by('-occurred_at')[:5])
        targets = {u.pk: u.username for u in User.objects.filter(pk__in=[r.resource_id for r in recent])}
        audit = [{'audit_log_id': str(r.audit_log_id), 'occurred_at': r.occurred_at,
                  'actor': r.actor_user.username if r.actor_user else 'System',
                  'action': ACTION_LABELS[r.action], 'record': targets.get(r.resource_id, 'Removed account')}
                 for r in recent]
        return Response({
            'accounts': accounts, 'audit': audit,
            'last_import': last_import(),
            'departments': [{'code': d.department_code, 'name': d.department_name}
                            for d in Department.objects.order_by('department_code')],
            'curriculum_versions': [{'id': str(v.pk), 'name': v.version_name, 'programme_code': v.programme.programme_code}
                                    for v in CurriculumVersion.objects.select_related('programme').order_by('programme__programme_code', '-effective_from')],
            'programmes': [{'code': p.programme_code, 'name': p.programme_name, 'department_code': p.department.department_code}
                           for p in Programme.objects.select_related('department').order_by('programme_code')],
        })

    def post(self, request):
        form = AccountSerializer(data=request.data)
        form.is_valid(raise_exception=True)
        user = services.create_account(request.user, form.validated_data)
        return Response(account_payload(user), status=status.HTTP_201_CREATED)


class AccountDetailView(AdminOnly):
    def patch(self, request, user_id):
        user = get_object_or_404(User, pk=user_id)
        if user.role_name is None:
            return Response({'detail': 'This account has no role.'}, status=status.HTTP_400_BAD_REQUEST)
        form = AccountSerializer(data=request.data, partial=True, target=user)
        form.is_valid(raise_exception=True)
        data = form.validated_data

        new_role = data.get('role', user.role_name)
        new_status = data.get('account_status', user.account_status)
        if user.pk == request.user.pk and (new_role != user.role_name or new_status != AccountStatus.ACTIVE):
            return Response({'detail': 'You cannot change your own role or deactivate your own account.'},
                            status=status.HTTP_400_BAD_REQUEST)
        removes_admin = user.role_name == Role.ADMIN and user.is_active and (
            new_role != Role.ADMIN or new_status != AccountStatus.ACTIVE)
        if removes_admin and not User.objects.filter(
                account_status=AccountStatus.ACTIVE, role_assignments__role__role_name=Role.ADMIN).exclude(pk=user.pk).exists():
            return Response({'detail': 'At least one active administrator must remain.'}, status=status.HTTP_400_BAD_REQUEST)

        user = services.update_account(request.user, user, data)
        return Response(account_payload(User.objects.select_related(
            'student_profile__programme__department', 'staff_profile__department').get(pk=user.pk)))


class SendResetView(AdminOnly):
    """Administrator-initiated reset (FR-08): sends the account holder a time-limited link. The administrator never sees or sets a password."""

    def post(self, request, user_id):
        from .password_reset import send_reset_email
        user = get_object_or_404(User, pk=user_id)
        if not user.is_active or user.role_name is None:
            return Response({'detail': 'Only an active account with a role can be sent a reset link.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            send_reset_email(user)
        except Exception:
            return Response({'detail': 'The email could not be sent. Check the email settings.'}, status=status.HTTP_503_SERVICE_UNAVAILABLE)
        AuditLog.record('password_reset_sent_by_admin', actor=request.user, resource_type='User', resource_id=user.user_id)
        return Response({'detail': 'A reset link was sent to the account holder.'})

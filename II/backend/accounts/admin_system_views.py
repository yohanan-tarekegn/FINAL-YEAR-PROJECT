from datetime import date

from django.db.models import Count, Q
from rest_framework.response import Response
from rest_framework.views import APIView

from . import config_settings
from .audit_labels import label_for
from .models import AccountStatus, AuditLog, Role, SystemConfiguration, User
from .permissions import role_required
from .role_info import ORDER, ROLE_INFO


class AdminOnly(APIView):
    permission_classes = [role_required(Role.ADMIN)]


class RolesView(AdminOnly):
    """Read-only. Permissions are defined in code (Table 4.1), not editable here."""

    def get(self, request):
        counts = {r['role_name']: r for r in Role.objects.annotate(
            total=Count('assignments'), active=Count('assignments', filter=Q(assignments__user__account_status=AccountStatus.ACTIVE)),
        ).values('role_name', 'total', 'active')}
        return Response({'roles': [{
            'role_name': name, 'label': ROLE_INFO[name][0], 'permitted_operations': ROLE_INFO[name][1],
            'accounts': counts.get(name, {}).get('total', 0), 'active_accounts': counts.get(name, {}).get('active', 0),
        } for name in ORDER]})


def _setting(key):
    row = SystemConfiguration.objects.filter(configuration_key=key).select_related('updated_by').first()
    info = config_settings.REGISTRY[key]
    return {
        'key': key, 'label': info['label'], 'description': info['description'], 'kind': info['kind'],
        'value': row.configuration_value if row else None,
        'updated_by': row.updated_by.username if row and row.updated_by else None,
        'updated_at': row.updated_at if row else None,
    }


class ConfigurationView(AdminOnly):
    def get(self, request):
        return Response({'settings': [_setting(k) for k in config_settings.REGISTRY]})


class ConfigurationDetailView(AdminOnly):
    def patch(self, request, key):
        if key not in config_settings.REGISTRY:
            return Response({'detail': 'Unknown setting.'}, status=404)
        if 'value' not in request.data:
            return Response({'detail': 'Send a value, or null to clear the setting.'}, status=400)
        raw = request.data['value']
        old = config_settings.get_value(key)
        if raw is None:  # clearing returns the setting to its default
            SystemConfiguration.objects.filter(configuration_key=key).delete()
            new, row_id = None, None
        else:
            try:
                new = config_settings.normalize(key, raw)
            except ValueError as e:
                return Response({'detail': str(e)}, status=400)
            row, _ = SystemConfiguration.objects.update_or_create(
                configuration_key=key, defaults={'configuration_value': new, 'updated_by': request.user})
            row_id = row.pk
        if new != old:
            AuditLog.record('configuration_changed', actor=request.user, resource_type='SystemConfiguration',
                            resource_id=row_id, key=key, **{'from': old, 'to': new})
        return Response(_setting(key))


class AuditLogView(AdminOnly):
    """Read-only list of recorded actions. There is no route that changes or deletes an entry."""
    PAGE_SIZE = 25

    def get(self, request):
        q = request.query_params
        logs = AuditLog.objects.select_related('actor_user').order_by('-occurred_at', '-audit_log_id')
        if q.get('action'):
            logs = logs.filter(action=q['action'])
        if q.get('actor'):
            logs = logs.filter(actor_user__username=q['actor'])
        if q.get('resource_type'):
            logs = logs.filter(resource_type=q['resource_type'])
        for param, lookup in (('date_from', 'occurred_at__date__gte'), ('date_to', 'occurred_at__date__lte')):
            if q.get(param):
                try:
                    logs = logs.filter(**{lookup: date.fromisoformat(q[param])})
                except ValueError:
                    return Response({'detail': 'Dates must look like 2026-12-31.'}, status=400)
        try:
            page = max(1, int(q.get('page', 1)))
            size = min(100, max(1, int(q.get('page_size', self.PAGE_SIZE))))
        except ValueError:
            return Response({'detail': 'Page numbers must be whole numbers.'}, status=400)
        total = logs.count()
        rows = list(logs[(page - 1) * size: page * size])
        users = {u.pk: u.username for u in User.objects.filter(pk__in=[r.resource_id for r in rows if r.resource_type == 'User'])}

        def record(r):
            if r.resource_type == 'User':
                return users.get(r.resource_id, 'Removed account') if r.resource_id else '-'
            if r.resource_type == 'SystemConfiguration' and r.context_summary:
                return r.context_summary.get('key', '-')
            return f'{r.resource_type} {str(r.resource_id)[:8]}' if r.resource_id else r.resource_type

        return Response({
            'count': total, 'page': page, 'page_size': size,
            'actions': [{'action': a, 'label': label_for(a)} for a in
                        AuditLog.objects.order_by().values_list('action', flat=True).distinct()],
            'results': [{
                'audit_log_id': str(r.audit_log_id), 'occurred_at': r.occurred_at,
                'actor': r.actor_user.username if r.actor_user else 'System', 'action': r.action,
                'action_label': label_for(r.action), 'resource_type': r.resource_type, 'record': record(r),
                'context_summary': r.context_summary} for r in rows],
        })

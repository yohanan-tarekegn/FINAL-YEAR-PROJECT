"""Report endpoints. The department is taken from the signed-in head's own staff record, never from the request, so a head
cannot ask for another department. Placement reports are aggregated and for placement personnel only."""
import csv

from django.http import Http404, HttpResponse
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Programme, Staff
from accounts.models import AuditLog, Role
from accounts.permissions import role_required
from . import builders
from .overview import dashboard_payload, programmes_payload


def _uuid_params(request, names):
    """Only well-formed ids are used as filters; anything else is ignored with a 400."""
    import uuid
    out = {}
    for n in names:
        v = request.query_params.get(n)
        if v:
            try:
                out[n] = str(uuid.UUID(v))
            except ValueError:
                raise Http404
    return out


def _safe(cell):
    """Stops spreadsheet programs from running a cell that starts like a formula."""
    text = '' if cell is None else str(cell)
    return "'" + text if text[:1] in ('=', '+', '-', '@', '\t', '\r') else text


def _csv(report, name):
    resp = HttpResponse(content_type='text/csv; charset=utf-8')
    resp['Content-Disposition'] = f'attachment; filename="{name}.csv"'
    w = csv.writer(resp)
    w.writerow([_safe(c) for c in report['columns']])
    for row in report['rows']:
        w.writerow([_safe(c) for c in row])
    return resp


class HeadView(APIView):
    permission_classes = [role_required(Role.HEAD)]

    def department(self, request):
        staff = Staff.objects.filter(user=request.user).select_related('department').first()
        if staff is None or staff.department is None:
            raise Http404
        return staff.department


class DashboardView(HeadView):
    def get(self, request):
        return Response(dashboard_payload(self.department(request)))


class ProgrammesView(HeadView):
    def get(self, request):
        return Response(programmes_payload(self.department(request)))


class FiltersView(HeadView):
    def get(self, request):
        d = self.department(request)
        return Response({'department': d.department_name, **builders.department_filters(d)})


class DepartmentReportView(HeadView):
    def get(self, request, kind):
        build = builders.DEPARTMENT_REPORTS.get(kind)
        if build is None:
            raise Http404
        d = self.department(request)
        params = _uuid_params(request, ('period', 'programme', 'course'))
        if 'programme' in params and not Programme.objects.filter(pk=params['programme'], department=d).exists():
            raise Http404  # another department's programme looks like a missing one
        report = build(d, params)
        if request.query_params.get('export') == 'csv':
            AuditLog.record('report_exported', actor=request.user, resource_type='Report', report=kind)
            return _csv(report, f'{kind}-report')
        return Response(report)


class PlacementReportView(APIView):
    permission_classes = [role_required(Role.PLACEMENT)]

    def get(self, request, kind):
        build = builders.PLACEMENT_REPORTS.get(kind)
        if build is None:
            raise Http404
        report = build(_uuid_params(request, ('cycle',)))
        if request.query_params.get('export') == 'csv':
            AuditLog.record('report_exported', actor=request.user, resource_type='Report', report=f'placement-{kind}')
            return _csv(report, f'placement-{kind}-report')
        return Response(report)

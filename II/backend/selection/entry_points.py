"""Past entry points (FR-78 to FR-80, SUC-018). The registrar provides the lowest points accepted in earlier years for each field and
Pre-Engineering department. The system stores them as given and never invents any. Selection advice uses them only to estimate a range,
and compares only years measured in the same way."""
from decimal import Decimal, InvalidOperation

from django.db import transaction
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from rest_framework import serializers, status
from rest_framework.parsers import JSONParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from academic import csvio
from accounts.models import AuditLog, Role
from accounts.paging import paginate
from accounts.permissions import role_required
from .models import EntryPoint, SelectionOption

REGISTRAR = [role_required(Role.REGISTRAR)]
COLUMNS = ['stage', 'option', 'entry_year', 'points', 'maximum_points', 'measurement']
MIN_YEAR, MAX_YEAR = 2000, 2100


def entry_data(e):
    return {'id': str(e.pk), 'option': {'id': str(e.selection_option_id), 'name': e.selection_option.name, 'stage': e.selection_option.stage},
            'entry_year': e.entry_year, 'points': float(e.points), 'maximum_points': float(e.maximum_points), 'measurement': e.measurement}


def _decimal(text, label, errors):
    try:
        value = Decimal(str(text).strip())
        if not value.is_finite() or abs(value) >= Decimal('10000'):
            raise InvalidOperation
        return value.quantize(Decimal('0.01'))
    except (InvalidOperation, ValueError):
        errors.append(f'{label} must be a number.')
        return None


def clean_entry(data, options, seen):
    """Checks one entry (form or file row). `options` maps (stage, lower name) to an option; `seen` holds the keys already in this request."""
    errors = []
    try:
        stage = int(str(data.get('stage', '')).strip())
    except ValueError:
        stage = None
    name = str(data.get('option', '')).strip()
    option = options.get((stage, name.lower())) if stage in (1, 2) and name else None
    if not name or stage not in (1, 2):
        errors.append('Give the stage (1 for a field, 2 for a Pre-Engineering department) and the name of the option.')
    elif option is None:
        errors.append(f'No option named "{name}" exists at stage {stage}. The fields and departments must be loaded first.')
    try:
        year = int(str(data.get('entry_year', '')).strip())
        if not MIN_YEAR <= year <= MAX_YEAR:
            raise ValueError
    except ValueError:
        year = None
        errors.append(f'The year must be a whole number from {MIN_YEAR} to {MAX_YEAR}.')
    points = _decimal(data.get('points', ''), 'The points', errors)
    maximum = _decimal(data.get('maximum_points', ''), 'The maximum points', errors)
    measurement = str(data.get('measurement', '')).strip()
    if not measurement or len(measurement) > 40:
        errors.append('Give the way the points were measured (up to 40 characters), for example Grade 12 total.')
    if points is not None and maximum is not None:
        if maximum <= 0:
            errors.append('The maximum points must be more than 0.')
        elif not 0 <= points <= maximum:
            errors.append('The points must be from 0 to the maximum points.')
    if errors:
        return None, errors
    key = (option.pk, year, measurement.lower())
    if key in seen:
        return None, ['This option, year and way of measurement already appear in an earlier row.']
    if EntryPoint.objects.filter(selection_option=option, entry_year=year, measurement__iexact=measurement).exists():
        return None, [f'{option.name} already has entry points for {year} measured as "{measurement}". Delete the old one first if it is wrong.']
    seen.add(key)
    return {'selection_option': option, 'entry_year': year, 'points': points, 'maximum_points': maximum, 'measurement': measurement}, []


def _options():
    return {(o.stage, o.name.lower()): o for o in SelectionOption.objects.filter(is_active=True)}


class EntryPointsView(APIView):
    permission_classes = REGISTRAR

    def get(self, request):
        qs = EntryPoint.objects.select_related('selection_option').order_by('selection_option__stage', 'selection_option__name', '-entry_year')
        option = request.query_params.get('option')
        if option:
            qs = qs.filter(selection_option_id=option)
        page, paging = paginate(request, qs)
        return Response({'entry_points': [entry_data(e) for e in page], 'paging': paging,
                         'options': [{'id': str(o.pk), 'name': o.name, 'stage': o.stage} for o in SelectionOption.objects.filter(is_active=True).order_by('stage', 'name')]})

    def post(self, request):
        clean, errors = clean_entry({k: str(v) for k, v in request.data.items()}, _options(), set())
        if errors:
            return Response({'detail': errors[0], 'errors': errors}, status=status.HTTP_400_BAD_REQUEST)
        e = EntryPoint.objects.create(provided_by=request.user.staff_profile, **clean)
        AuditLog.record('entry_point_added', actor=request.user, resource_type='EntryPoint', resource_id=e.pk)
        return Response(entry_data(e), status=status.HTTP_201_CREATED)


class EntryPointView(APIView):
    permission_classes = REGISTRAR

    def delete(self, request, pk):
        e = get_object_or_404(EntryPoint, pk=pk)
        AuditLog.record('entry_point_deleted', actor=request.user, resource_type='EntryPoint', resource_id=e.pk)
        e.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class EntryPointUploadView(APIView):
    """`mode=check` previews the file; `mode=publish` stores every row, or nothing if any row has a problem."""

    permission_classes = REGISTRAR
    parser_classes = [MultiPartParser, JSONParser]

    @transaction.atomic
    def post(self, request):
        mode = request.data.get('mode', 'check')
        if mode not in ('check', 'publish'):
            return Response({'detail': 'The mode must be check or publish.'}, status=status.HTTP_400_BAD_REQUEST)
        rows = csvio.read_rows(request.FILES.get('file'), COLUMNS)
        options, seen, clean_rows, problems = _options(), set(), [], []
        for number, row in rows:
            clean, errors = clean_entry(row, options, seen)
            if errors:
                problems.extend({'row': number, 'message': m} for m in errors)
            else:
                clean_rows.append((number, clean))
        if problems:
            return Response({'detail': f'{len(problems)} problem(s) found. Nothing was saved.', 'ok': False, 'errors': problems},
                            status=status.HTTP_400_BAD_REQUEST)
        preview = [{'row': n, 'option': c['selection_option'].name, 'entry_year': c['entry_year'], 'points': float(c['points']),
                    'maximum_points': float(c['maximum_points']), 'measurement': c['measurement']} for n, c in clean_rows]
        if mode == 'check':
            return Response({'ok': True, 'saved': False, 'count': len(preview), 'preview': preview[:200]})
        staff = request.user.staff_profile
        EntryPoint.objects.bulk_create([EntryPoint(provided_by=staff, **c) for _, c in clean_rows])
        AuditLog.record('entry_points_uploaded', actor=request.user, resource_type='EntryPoint', resource_id=None)
        return Response({'ok': True, 'saved': True, 'count': len(preview)}, status=status.HTTP_201_CREATED)


class EntryPointTemplateView(APIView):
    permission_classes = REGISTRAR

    def get(self, request):
        text = ('stage,option,entry_year,points,maximum_points,measurement\n'
                '1,Sample field,2023,310,600,Grade 12 total\n'
                '1,Sample field,2024,325,600,Grade 12 total\n')
        res = HttpResponse(text, content_type='text/csv')
        res['Content-Disposition'] = 'attachment; filename="entry-points-template.csv"'
        return res

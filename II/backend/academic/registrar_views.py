"""Registrar: semester dates, class timetable, examination timetable and publishing (FR-62 to FR-65).

The registrar sees the schedule only; nothing here reads student data. Students see events of published periods."""
import re
from datetime import datetime, time, timedelta

from django.db import transaction
from django.http import HttpResponse
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from rest_framework import serializers, status
from rest_framework.parsers import JSONParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.notifications import notify_schedule
from accounts.models import AuditLog, Role
from accounts.paging import paginate
from accounts.permissions import role_required
from . import csvio
from .models import AcademicPeriod, CourseOffering, ScheduleEvent

REGISTRAR = [role_required(Role.REGISTRAR)]
YEAR = re.compile(r'^(\d{4})/(\d{2})$')
KINDS = (ScheduleEvent.CLASS, ScheduleEvent.EXAMINATION)
COLUMNS = ['course_code', 'section', 'event_type', 'starts_at', 'ends_at']
OPTIONAL = ['room', 'title']


def period_data(p):
    return {'id': str(p.pk), 'academic_year': p.academic_year, 'semester': p.semester, 'label': p.label, 'start_date': p.start_date,
            'end_date': p.end_date, 'status': p.status, 'event_count': p.schedule_events.exclude(event_type='semester_date').count()}


class PeriodSerializer(serializers.Serializer):
    academic_year = serializers.CharField(max_length=9)
    semester = serializers.IntegerField(min_value=1, max_value=3)
    start_date = serializers.DateField()
    end_date = serializers.DateField()

    def validate_academic_year(self, value):
        m = YEAR.match(value)
        if not m or int(m.group(2)) != (int(m.group(1)) + 1) % 100:
            raise serializers.ValidationError('Write the academic year like 2026/27.')
        return value

    def validate(self, data):
        if data['end_date'] < data['start_date']:
            raise serializers.ValidationError('The last day cannot be before the first day.')
        return data


class PeriodsView(APIView):
    permission_classes = REGISTRAR

    def get(self, request):
        periods = AcademicPeriod.objects.order_by('-start_date')
        return Response({'periods': [period_data(p) for p in periods]})

    def post(self, request):
        form = PeriodSerializer(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        if AcademicPeriod.objects.filter(academic_year=d['academic_year'], semester=d['semester']).exists():
            return Response({'detail': 'This semester already exists.'}, status=status.HTTP_400_BAD_REQUEST)
        p = AcademicPeriod.objects.create(**d, status=AcademicPeriod.DRAFT)
        return Response(period_data(p), status=status.HTTP_201_CREATED)


def _period(pk):
    from django.shortcuts import get_object_or_404
    return get_object_or_404(AcademicPeriod, pk=pk)


class PeriodView(APIView):
    permission_classes = REGISTRAR

    def patch(self, request, pk):
        p = _period(pk)
        if p.status == AcademicPeriod.CLOSED:
            return Response({'detail': 'A closed semester cannot be changed.'}, status=status.HTTP_400_BAD_REQUEST)
        form = PeriodSerializer(data={'academic_year': p.academic_year, 'semester': p.semester, 'start_date': str(p.start_date),
                                      'end_date': str(p.end_date), **{k: v for k, v in request.data.items() if k in ('start_date', 'end_date')}})
        form.is_valid(raise_exception=True)
        p.start_date, p.end_date = form.validated_data['start_date'], form.validated_data['end_date']
        p.save(update_fields=['start_date', 'end_date'])
        if p.status == AcademicPeriod.PUBLISHED:
            _sync_semester_dates(p)
            AuditLog.record('semester_dates_changed', actor=request.user, resource_type='AcademicPeriod', resource_id=p.pk)
        return Response(period_data(p))


def _sync_semester_dates(period):
    """The first and the last day of a published semester are shown to students as schedule events of type 'semester date'."""
    period.schedule_events.filter(event_type=ScheduleEvent.SEMESTER_DATE).delete()
    tz = timezone.get_current_timezone()
    for title, day in (('Semester starts', period.start_date), ('Semester ends', period.end_date)):
        start = timezone.make_aware(datetime.combine(day, time.min), tz)
        ScheduleEvent.objects.create(academic_period=period, event_type=ScheduleEvent.SEMESTER_DATE, title=title,
                                     starts_at=start, ends_at=start + timedelta(hours=23, minutes=59))


def readiness(period):
    """What the registrar should know before publishing. `blocking` items stop the publication."""
    checks = []
    events = period.schedule_events.exclude(event_type=ScheduleEvent.SEMESTER_DATE)
    classes, exams = events.filter(event_type=ScheduleEvent.CLASS).count(), events.filter(event_type=ScheduleEvent.EXAMINATION).count()
    clash, section_clash = _room_clashes(events), _section_clashes(events)
    checks.append({'ok': period.start_date < period.end_date, 'blocking': True, 'text': 'The semester has a first day before its last day.'})
    checks.append({'ok': AcademicPeriod.objects.exclude(pk=period.pk).filter(
        status=AcademicPeriod.PUBLISHED, start_date__lte=period.end_date, end_date__gte=period.start_date).count() == 0,
        'blocking': False, 'text': 'No other published semester overlaps these dates.'})
    checks.append({'ok': classes > 0, 'blocking': False, 'text': f'Class timetable: {classes} session(s).'})
    checks.append({'ok': exams > 0, 'blocking': False, 'text': f'Examination timetable: {exams} examination(s).'})
    checks.append({'ok': not clash, 'blocking': True,
                   'text': 'No room is used by two events at the same time.' if not clash else 'Room clashes: ' + '; '.join(clash[:5])})
    checks.append({'ok': not section_clash, 'blocking': True,
                   'text': 'No course section has two events at the same time.' if not section_clash else 'Section clashes: ' + '; '.join(section_clash[:5])})
    return checks


def _overlaps(rows, key):
    """Pairs of events with the same key (room or course section) whose times overlap. Every pair is compared, not only neighbours."""
    groups, out = {}, []
    for e in rows:
        groups.setdefault(key(e), []).append(e)
    for k, items in groups.items():
        items.sort(key=lambda e: e.starts_at)
        for i, a in enumerate(items):
            for b in items[i + 1:]:
                if b.starts_at >= a.ends_at:
                    break
                out.append((k, a, b))
    return out


def _room_clashes(events):
    return [f'{room}: {a.title} and {b.title}' for room, a, b in _overlaps(events.exclude(room=''), lambda e: e.room)]


def _section_clashes(events):
    rows = events.exclude(course_offering=None).select_related('course_offering__course')
    return [f'{a.course_offering.course.course_code} section {a.course_offering.section}: {a.title} and {b.title}'
            for _, a, b in _overlaps(rows, lambda e: e.course_offering_id)]


class PublishView(APIView):
    permission_classes = REGISTRAR

    def get(self, request, pk):
        p = _period(pk)
        checks = readiness(p)
        return Response({'period': period_data(p), 'checks': checks,
                         'can_publish': p.status == AcademicPeriod.DRAFT and all(c['ok'] or not c['blocking'] for c in checks)})

    @transaction.atomic
    def post(self, request, pk):
        p = _period(pk)
        if p.status != AcademicPeriod.DRAFT:
            return Response({'detail': 'Only a draft semester can be published.'}, status=status.HTTP_400_BAD_REQUEST)
        if any(not c['ok'] and c['blocking'] for c in readiness(p)):
            return Response({'detail': 'The semester cannot be published until the blocking checks pass.'}, status=status.HTTP_400_BAD_REQUEST)
        p.status, p.published_by = AcademicPeriod.PUBLISHED, request.user.staff_profile
        p.save(update_fields=['status', 'published_by'])
        _sync_semester_dates(p)
        AuditLog.record('schedule_published', actor=request.user, resource_type='AcademicPeriod', resource_id=p.pk)
        notify_schedule(p.offerings.all(), f'The timetable for {p.label} was published.')
        return Response(period_data(p))


class CloseView(APIView):
    permission_classes = REGISTRAR

    def post(self, request, pk):
        p = _period(pk)
        if p.status != AcademicPeriod.PUBLISHED:
            return Response({'detail': 'Only a published semester can be closed.'}, status=status.HTTP_400_BAD_REQUEST)
        p.status = AcademicPeriod.CLOSED
        p.save(update_fields=['status'])
        AuditLog.record('semester_closed', actor=request.user, resource_type='AcademicPeriod', resource_id=p.pk)
        return Response(period_data(p))


# ---- events -------------------------------------------------------------------------------------------------------

def _aware(text):
    try:
        value = parse_datetime(text.strip()) if text else None
    except ValueError:
        value = None
    if value is None:
        return None
    return timezone.make_aware(value) if timezone.is_naive(value) else value


def clean_event(period, offerings, data, allowed_kinds=KINDS):
    """Checks one event (form entry or file row). Returns (clean, errors). `offerings` maps (course code, section) to an offering."""
    errors = []
    code, section = data.get('course_code', '').strip(), data.get('section', '').strip()
    offering = offerings.get((code.upper(), section.upper()))
    if not code or not section:
        errors.append('Give the course code and the section.')
    elif offering is None:
        errors.append(f'No offering of {code}, section {section}, exists in this semester. The department head creates offerings.')
    kind = data.get('event_type', '').strip().lower()
    if kind not in allowed_kinds:
        errors.append('The event type must be ' + ' or '.join(allowed_kinds) + '.')
    start, end = _aware(data.get('starts_at', '')), _aware(data.get('ends_at', ''))
    if start is None or end is None:
        errors.append('Write the start and end like 2026-10-12 08:30.')
    elif end <= start:
        errors.append('The end must be after the start.')
    elif not (period.start_date <= timezone.localtime(start).date() <= period.end_date and
              period.start_date <= timezone.localtime(end).date() <= period.end_date):
        errors.append('The event is outside the dates of the semester.')
    room = data.get('room', '').strip()
    if len(room) > 40:
        errors.append('The room name is longer than 40 characters.')
    title = data.get('title', '').strip() or (f'{code.upper()} {kind}' if code and kind else '')
    if len(title) > 150:
        errors.append('The title is longer than 150 characters.')
    if errors:
        return None, errors
    return {'academic_period': period, 'course_offering': offering, 'event_type': kind, 'title': title, 'starts_at': start,
            'ends_at': end, 'room': room}, []


def _offering_map(period):
    return {(o.course.course_code.upper(), o.section.upper()): o for o in CourseOffering.objects.filter(academic_period=period).select_related('course')}


def event_data(e):
    return {'id': str(e.pk), 'course_code': e.course_offering.course.course_code if e.course_offering else None,
            'section': e.course_offering.section if e.course_offering else None, 'event_type': e.event_type, 'title': e.title,
            'starts_at': e.starts_at, 'ends_at': e.ends_at, 'room': e.room}


class EventsView(APIView):
    permission_classes = REGISTRAR

    def get(self, request, pk):
        p = _period(pk)
        events = p.schedule_events.exclude(event_type=ScheduleEvent.SEMESTER_DATE).select_related('course_offering__course')
        kind = request.query_params.get('kind')
        if kind in KINDS:
            events = events.filter(event_type=kind)
        offerings = [{'id': str(o.pk), 'label': f'{o.course.course_code} {o.course.title}, section {o.section}',
                      'course_code': o.course.course_code, 'section': o.section}
                     for o in CourseOffering.objects.filter(academic_period=p).select_related('course').order_by('course__course_code', 'section')]
        page, paging = paginate(request, events.order_by('starts_at'))
        return Response({'period': period_data(p), 'events': [event_data(e) for e in page], 'paging': paging, 'offerings': offerings})

    def post(self, request, pk):
        p = _period(pk)
        if p.status == AcademicPeriod.CLOSED:
            return Response({'detail': 'A closed semester cannot be changed.'}, status=status.HTTP_400_BAD_REQUEST)
        clean, errors = clean_event(p, _offering_map(p), {k: str(v) for k, v in request.data.items()})
        if errors:
            return Response({'detail': errors[0], 'errors': errors}, status=status.HTTP_400_BAD_REQUEST)
        e = ScheduleEvent.objects.create(**clean)
        if p.status == AcademicPeriod.PUBLISHED:
            AuditLog.record('schedule_changed', actor=request.user, resource_type='AcademicPeriod', resource_id=p.pk)
            if e.course_offering_id:
                notify_schedule([e.course_offering], f'The timetable for {e.course_offering.course.course_code} was updated.')
        return Response(event_data(e), status=status.HTTP_201_CREATED)


class EventView(APIView):
    permission_classes = REGISTRAR

    def delete(self, request, pk):
        from django.shortcuts import get_object_or_404
        e = get_object_or_404(ScheduleEvent.objects.exclude(event_type=ScheduleEvent.SEMESTER_DATE), pk=pk)
        if e.academic_period.status == AcademicPeriod.CLOSED:
            return Response({'detail': 'A closed semester cannot be changed.'}, status=status.HTTP_400_BAD_REQUEST)
        if e.academic_period.status == AcademicPeriod.PUBLISHED:
            AuditLog.record('schedule_changed', actor=request.user, resource_type='AcademicPeriod', resource_id=e.academic_period_id)
            if e.course_offering_id:
                notify_schedule([e.course_offering], f'The timetable for {e.course_offering.course.course_code} was updated.')
        e.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class UploadView(APIView):
    """`mode=check` reads the file and returns a preview. `mode=publish` saves every row, or nothing if any row has a problem."""

    permission_classes = REGISTRAR
    parser_classes = [MultiPartParser, JSONParser]

    @transaction.atomic
    def post(self, request, pk):
        p = _period(pk)
        if p.status == AcademicPeriod.CLOSED:
            return Response({'detail': 'A closed semester cannot be changed.'}, status=status.HTTP_400_BAD_REQUEST)
        kind = request.data.get('kind')
        allowed = (kind,) if kind in KINDS else KINDS
        mode = request.data.get('mode', 'check')
        if mode not in ('check', 'publish'):
            return Response({'detail': 'The mode must be check or publish.'}, status=status.HTTP_400_BAD_REQUEST)
        rows = csvio.read_rows(request.FILES.get('file'), COLUMNS, OPTIONAL)
        offerings = _offering_map(p)
        clean_rows, problems, seen = [], [], set()
        for number, row in rows:
            clean, errors = clean_event(p, offerings, row, allowed)
            if clean:
                key = (clean['course_offering'].pk, clean['event_type'], clean['starts_at'])
                if key in seen:
                    errors = ['This row repeats an earlier row.']
                seen.add(key)
            if errors:
                problems.extend({'row': number, 'message': m} for m in errors)
            else:
                clean_rows.append((number, clean))
        if problems:
            return Response({'detail': f'{len(problems)} problem(s) found. Nothing was saved.', 'ok': False, 'errors': problems},
                            status=status.HTTP_400_BAD_REQUEST)
        preview = [{'row': n, 'course_code': c['course_offering'].course.course_code, 'section': c['course_offering'].section,
                    'event_type': c['event_type'], 'starts_at': c['starts_at'], 'ends_at': c['ends_at'], 'room': c['room']}
                   for n, c in clean_rows]
        if mode == 'check':
            return Response({'ok': True, 'saved': False, 'count': len(preview), 'preview': preview[:200]})
        ScheduleEvent.objects.bulk_create([ScheduleEvent(**c) for _, c in clean_rows])
        AuditLog.record('schedule_uploaded', actor=request.user, resource_type='AcademicPeriod', resource_id=p.pk)
        return Response({'ok': True, 'saved': True, 'count': len(preview)}, status=status.HTTP_201_CREATED)


class TemplateView(APIView):
    permission_classes = REGISTRAR

    def get(self, request):
        text = ('course_code,section,event_type,starts_at,ends_at,room,title\n'
                'SAMPLE-101,A,class,2026-10-12 08:30,2026-10-12 10:30,Room 1,\n'
                'SAMPLE-101,A,examination,2027-01-20 09:00,2027-01-20 12:00,Hall 2,Final examination\n')
        res = HttpResponse(text, content_type='text/csv')
        res['Content-Disposition'] = 'attachment; filename="schedule-template.csv"'
        return res

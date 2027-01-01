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
from .models import AcademicPeriod, Course, CourseOffering, LecturerAssignment, ScheduleEvent, Staff

REGISTRAR = [role_required(Role.REGISTRAR)]
YEAR = re.compile(r'^(\d{4})/(\d{2})$')
KINDS = (ScheduleEvent.CLASS, ScheduleEvent.EXAMINATION)
COLUMNS = ['course_code', 'section', 'event_type', 'starts_at', 'ends_at']
OPTIONAL = ['room', 'title', 'lecturer_email']


def period_data(p):
    return {'id': str(p.pk), 'academic_year': p.academic_year, 'semester': p.semester, 'label': p.label, 'start_date': p.start_date,
            'end_date': p.end_date, 'add_drop_deadline': p.add_drop_deadline, 'status': p.status, 'event_count': p.schedule_events.exclude(event_type='semester_date').count()}


class PeriodSerializer(serializers.Serializer):
    academic_year = serializers.CharField(max_length=9)
    semester = serializers.IntegerField(min_value=1, max_value=3)
    start_date = serializers.DateField()
    end_date = serializers.DateField()
    add_drop_deadline = serializers.DateField(required=False, allow_null=True)

    def validate_academic_year(self, value):
        m = YEAR.match(value)
        if not m or int(m.group(2)) != (int(m.group(1)) + 1) % 100:
            raise serializers.ValidationError('Write the academic year like 2026/27.')
        return value

    def validate(self, data):
        if data['end_date'] < data['start_date']:
            raise serializers.ValidationError('The last day cannot be before the first day.')
        deadline = data.get('add_drop_deadline')
        if deadline and not data['start_date'] <= deadline <= data['end_date']:
            raise serializers.ValidationError('The last day to add or drop must be within the semester.')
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
        if not d.get('add_drop_deadline'):
            return Response({'detail': 'Enter the last day to add or drop a course.'}, status=status.HTTP_400_BAD_REQUEST)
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
                                      'end_date': str(p.end_date), 'add_drop_deadline': str(p.add_drop_deadline) if p.add_drop_deadline else None,
                                      **{k: v for k, v in request.data.items() if k in ('start_date', 'end_date', 'add_drop_deadline')}})
        form.is_valid(raise_exception=True)
        p.start_date, p.end_date = form.validated_data['start_date'], form.validated_data['end_date']
        p.add_drop_deadline = form.validated_data.get('add_drop_deadline')
        p.save(update_fields=['start_date', 'end_date', 'add_drop_deadline'])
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
    checks.append({'ok': period.add_drop_deadline is not None, 'blocking': False,
                   'text': 'The last day to add or drop a course is entered.' if period.add_drop_deadline else
                   'The last day to add or drop a course is not entered. Workload advice will then suggest no course change.'})
    checks.append({'ok': classes > 0, 'blocking': False, 'text': f'Class timetable: {classes} session(s).'})
    checks.append({'ok': exams > 0, 'blocking': False, 'text': f'Examination timetable: {exams} examination(s).'})
    unnamed = events.filter(event_type=ScheduleEvent.CLASS, lecturer_email='').count()
    checks.append({'ok': unnamed == 0, 'blocking': True,
                   'text': 'Every class session names its lecturer.' if not unnamed else f'{unnamed} class session(s) do not name a lecturer.'})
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
        link_lecturers(p)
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


def link_lecturers(period):
    """Creates the links between lecturers and sections from the class timetable, and removes links of lecturers who are no longer listed.
    Only offerings whose class rows name a lecturer are touched, so older links made before version 9 stay as they are."""
    rows = period.schedule_events.filter(event_type=ScheduleEvent.CLASS).exclude(lecturer_email='')
    wanted = {}
    for e in rows:
        wanted.setdefault(e.course_offering_id, set()).add(e.lecturer_email.lower())
    for offering_id, emails in wanted.items():
        staff = {s.pk for s in Staff.objects.filter(user__email__in=emails)}
        for sid in staff:
            LecturerAssignment.objects.get_or_create(course_offering_id=offering_id, staff_id=sid)
        LecturerAssignment.objects.filter(course_offering_id=offering_id).exclude(staff_id__in=staff).delete()
    # An offering that no row mentions any more and that no student uses is removed.
    for o in CourseOffering.objects.filter(academic_period=period, schedule_events__isnull=True, student_courses__isnull=True):
        o.delete()


def lecturer_named(email):
    return Staff.objects.filter(user__email__iexact=email, user__account_status='active',
                                user__role_assignments__role__role_name=Role.LECTURER).first()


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
    """Checks one event (form entry or file row). Returns (clean, errors). `offerings` maps (course code, section) to an offering.
    A class row may name a section that has no offering yet: the offering is created when the row is saved (see `attach_offering`)."""
    errors = []
    code, section = data.get('course_code', '').strip(), data.get('section', '').strip()
    kind = data.get('event_type', '').strip().lower()
    offering = offerings.get((code.upper(), section.upper()))
    course = None
    if not code or not section:
        errors.append('Give the course code and the section.')
    elif kind == ScheduleEvent.CLASS and offering is None:
        course = Course.objects.filter(course_code__iexact=code).first()
        if course is None:
            errors.append(f'Unknown course code {code}. The course must be in a published curriculum.')
    elif offering is None:
        errors.append(f'{code}, section {section}, is not in the class timetable of this semester. Enter the class timetable first.')
    if kind not in allowed_kinds:
        errors.append('The event type must be ' + ' or '.join(allowed_kinds) + '.')
    lecturer = data.get('lecturer_email', '').strip()
    if kind == ScheduleEvent.CLASS:
        if not lecturer:
            errors.append('Give the email address of the lecturer of this section.')
        elif lecturer_named(lecturer) is None:
            errors.append(f'No active lecturer account has the email {lecturer}. Lecturer accounts are created at setup.')
    else:
        lecturer = ''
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
            'ends_at': end, 'room': room, 'lecturer_email': lecturer.lower(), '_course': course, '_section': section.upper()}, []


def attach_offering(clean):
    """Gives a class row its offering, creating the offering when the section is new. Returns the values to save the event with."""
    values = {k: v for k, v in clean.items() if not k.startswith('_')}
    if values['course_offering'] is None:
        values['course_offering'], _ = CourseOffering.objects.get_or_create(
            course=clean['_course'], academic_period=clean['academic_period'], section=clean['_section'])
    return values


def _offering_map(period):
    return {(o.course.course_code.upper(), o.section.upper()): o for o in CourseOffering.objects.filter(academic_period=period).select_related('course')}


def event_data(e):
    return {'id': str(e.pk), 'course_code': e.course_offering.course.course_code if e.course_offering else None,
            'section': e.course_offering.section if e.course_offering else None, 'event_type': e.event_type, 'title': e.title,
            'starts_at': e.starts_at, 'ends_at': e.ends_at, 'room': e.room, 'lecturer_email': e.lecturer_email}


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
        e = ScheduleEvent.objects.create(**attach_offering(clean))
        if p.status == AcademicPeriod.PUBLISHED:
            link_lecturers(p)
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
        period = e.academic_period
        e.delete()
        if period.status == AcademicPeriod.PUBLISHED:
            link_lecturers(period)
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
                key = (row.get('course_code', '').strip().upper(), clean['_section'], clean['event_type'], clean['starts_at'], clean['lecturer_email'])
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
        preview = [{'row': n, 'course_code': (c['course_offering'].course if c['course_offering'] else c['_course']).course_code, 'section': c['_section'],
                    'event_type': c['event_type'], 'lecturer_email': c['lecturer_email'], 'starts_at': c['starts_at'], 'ends_at': c['ends_at'], 'room': c['room']}
                   for n, c in clean_rows]
        if mode == 'check':
            return Response({'ok': True, 'saved': False, 'count': len(preview), 'preview': preview[:200]})
        for _, c in clean_rows:
            ScheduleEvent.objects.create(**attach_offering(c))
        if p.status == AcademicPeriod.PUBLISHED:
            link_lecturers(p)
        AuditLog.record('schedule_uploaded', actor=request.user, resource_type='AcademicPeriod', resource_id=p.pk)
        return Response({'ok': True, 'saved': True, 'count': len(preview)}, status=status.HTTP_201_CREATED)


class TemplateView(APIView):
    permission_classes = REGISTRAR

    def get(self, request):
        text = ('course_code,section,event_type,starts_at,ends_at,room,title,lecturer_email\n'
                'SAMPLE-101,A,class,2026-10-12 08:30,2026-10-12 10:30,Room 1,,lecturer@example.test\n'
                'SAMPLE-101,A,examination,2027-01-20 09:00,2027-01-20 12:00,Hall 2,Final examination,\n')
        res = HttpResponse(text, content_type='text/csv')
        res['Content-Disposition'] = 'attachment; filename="schedule-template.csv"'
        return res

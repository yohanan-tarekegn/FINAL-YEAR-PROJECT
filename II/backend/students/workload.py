"""Workload analysis for one student and period (SUC-005, FR-49 to FR-57). Rule-based; nothing here is a prediction.

Facts (credit totals, overlaps, deadline dates) are always computed. A *concern* is only raised when the university's
criterion for it has been entered in System Configuration; the criteria are not in the documentation and are never guessed.
"""
from collections import defaultdict
from datetime import timedelta

from django.utils import timezone

from academic.models import AcademicPeriod, AssessmentMark, Prerequisite, ScheduleEvent, StudentCourse
from accounts import config_settings as cfg
from . import records
from .dashboard import advanced_features


def _overlap(a, b):
    return a.starts_at < b.ends_at and b.starts_at < a.ends_at


def _label(e):
    return f'{e.course_offering.course.course_code} {e.event_type}'


def _suggestions(student, clashes, regs, events_by_offering):
    """FR-57: another section of the same course in the period whose events do not clash with the rest of the timetable."""
    from academic.models import CourseOffering
    out = []
    mine = {r.course_offering_id for r in regs}
    for c in clashes:
        for offering_id in {c['offering_a'], c['offering_b']}:
            offering = next(r.course_offering for r in regs if r.course_offering_id == offering_id)
            others = [e for oid, evs in events_by_offering.items() if oid != offering_id for e in evs]
            for alt in CourseOffering.objects.filter(course=offering.course, academic_period=offering.academic_period).exclude(pk__in=mine):
                alt_events = list(alt.schedule_events.select_related('course_offering__course'))
                if alt_events and not any(_overlap(a, b) for a in alt_events for b in others):
                    out.append(f'Section {alt.section} of {offering.course.course_code} does not clash with your other courses.')
                    break
    return sorted(set(out))


def build(student, period_id=None):
    if not advanced_features(student)['study_plan']:  # workload analysis is limited to the same departments as study planning
        return {'eligible': False}
    period = (AcademicPeriod.objects.filter(pk=period_id).first() if period_id
              else AcademicPeriod.objects.filter(status=AcademicPeriod.OPEN).order_by('-start_date').first())
    periods = [{'id': str(p.pk), 'label': p.label} for p in AcademicPeriod.objects.order_by('-start_date')]
    if period is None:
        return {'eligible': True, 'period': None, 'periods': periods}

    regs = list(StudentCourse.objects.filter(student=student, course_offering__academic_period=period)
                .exclude(course_status=StudentCourse.DROPPED).select_related('course_offering__course')
                .order_by('course_offering__course__course_code'))
    offering_ids = [r.course_offering_id for r in regs]
    out = {'eligible': True, 'period': {'id': str(period.pk), 'label': period.label}, 'periods': periods, 'notes': []}

    # FR-49 / FR-51 credits
    total = sum(float(r.course_offering.course.credit_hours) for r in regs)
    limit = cfg.number_setting(cfg.WORKLOAD_MAX_CREDITS)
    out['credits'] = {'total': total, 'courses': [{'course_code': r.course_offering.course.course_code, 'course_title': r.course_offering.course.title,
                                                  'credit_hours': float(r.course_offering.course.credit_hours)} for r in regs],
                      'limit': float(limit) if limit is not None else None, 'concern': limit is not None and total > float(limit)}
    if limit is None:
        out['notes'].append('The credit load that counts as a concern has not been entered by the administrator, so the total is shown without a warning.')

    # FR-52 / FR-53 timetable and examination overlaps
    events = list(ScheduleEvent.objects.filter(course_offering_id__in=offering_ids).select_related('course_offering__course').order_by('starts_at'))
    by_offering = defaultdict(list)
    for e in events:
        by_offering[e.course_offering_id].append(e)
    timetable, exams = [], []
    for i, a in enumerate(events):
        for b in events[i + 1:]:
            if b.starts_at >= a.ends_at:
                break
            if a.course_offering_id != b.course_offering_id and _overlap(a, b):
                row = {'course_a': _label(a), 'course_b': _label(b), 'start': max(a.starts_at, b.starts_at),
                       'end': min(a.ends_at, b.ends_at), 'offering_a': a.course_offering_id, 'offering_b': b.course_offering_id}
                (exams if ScheduleEvent.EXAMINATION in (a.event_type, b.event_type) else timetable).append(row)
    out['timetable_overlaps'], out['exam_conflicts'] = timetable, exams
    out['scheduled_hours'] = round(sum((e.ends_at - e.starts_at).total_seconds() for e in events) / 3600, 2) if events else None
    if not events:
        out['notes'].append('No timetable has been entered for your courses, so overlaps and examination conflicts cannot be checked.')

    # FR-54 deadlines
    marks = list(AssessmentMark.objects.filter(student_course__in=regs, due_at__isnull=False)
                 .select_related('student_course__course_offering__course').order_by('due_at'))
    for m in marks:
        m.due_date = timezone.localtime(m.due_at).date()
    deadlines = [{'course_code': m.student_course.course_offering.course.course_code, 'title': m.assessment_type.capitalize(),
                  'due_date': m.due_date, 'weight': float(m.weight), 'scored': m.mark is not None} for m in marks]
    out['deadlines'] = deadlines
    days, most = cfg.number_setting(cfg.DEADLINE_WINDOW_DAYS), cfg.number_setting(cfg.DEADLINE_WINDOW_MAX)
    out['deadline_concentrations'] = []
    if days is None or most is None:
        out['notes'].append('The rule for a deadline concentration has not been entered by the administrator, so deadlines are listed without a warning.')
    else:
        window = timedelta(days=int(days))
        seen = set()
        for i, first in enumerate(marks):
            group = [a for a in marks[i:] if a.due_date < first.due_date + window]
            key = tuple(a.pk for a in group)
            if len(group) > int(most) and key not in seen and not any(set(key) <= set(s) for s in seen):
                seen.add(key)
                out['deadline_concentrations'].append({'from': group[0].due_date, 'to': group[-1].due_date, 'count': len(group),
                                                       'items': [f'{a.student_course.course_offering.course.course_code}: {a.assessment_type.capitalize()}' for a in group]})

    # FR-55 repeated courses and prerequisite difficulties
    out['repeated_courses'] = [f'{r.course_offering.course.course_code} (attempt {r.attempt_number})' for r in regs if r.attempt_number > 1]
    out['prerequisite_issues'] = []
    if cfg.pass_threshold() is None:
        out['notes'].append('Prerequisite difficulties cannot be checked until the approved pass mark is entered.')
    else:
        passed = {c['course_code'] for c in records.progress(student)['courses'] if c['status'] == 'completed'}
        for r in regs:
            missing = [p.prerequisite_course.course_code for p in
                       Prerequisite.objects.filter(course=r.course_offering.course).select_related('prerequisite_course')
                       if p.prerequisite_course.course_code not in passed]
            if missing:
                out['prerequisite_issues'].append(f"{r.course_offering.course.course_code} needs {', '.join(missing)}, which you have not completed.")

    out['suggestions'] = _suggestions(student, timetable + exams, regs, by_offering)
    out['has_concerns'] = bool(out['credits']['concern'] or timetable or exams or out['deadline_concentrations']
                               or out['prerequisite_issues'])
    # JSON-safe ids
    for rows in (timetable, exams):
        for row in rows:
            row['offering_a'], row['offering_b'] = str(row['offering_a']), str(row['offering_b'])
    return out

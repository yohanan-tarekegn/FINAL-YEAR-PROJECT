"""Suggested study schedule and plan checks (SUC-007, FR-72, FR-73, FR-75, FR-76). Deterministic rules, no prediction.

The schedule fills the student's weekly availability with the open tasks, earliest deadline first. A task with a deadline
that cannot be met, or a period whose required study time exceeds the time available before it, is reported as a conflict.
"""
from collections import defaultdict
from datetime import date, datetime, timedelta

from django.utils import timezone

HORIZON_DAYS = 56          # how far ahead a suggested schedule is built
SUGGESTION_DAYS = 14       # upcoming assessments within this many days get a suggested study task
OPEN = ('not_started', 'in_progress', 'deferred')


def _minutes(start, end):
    return (end.hour * 60 + end.minute) - (start.hour * 60 + start.minute)


def slots_from(availability, today, now):
    """Concrete dated slots from today onward, earliest first, with today's past time removed."""
    by_day = defaultdict(list)
    for a in availability:
        by_day[a.day_of_week].append(a)
    out = []
    for offset in range(HORIZON_DAYS):
        day = today + timedelta(days=offset)
        for a in sorted(by_day.get(day.isoweekday(), []), key=lambda s: s.start_time):
            start = a.start_time
            if offset == 0:
                if a.end_time <= now.time():
                    continue
                start = max(start, now.time().replace(second=0, microsecond=0))
            m = _minutes(start, a.end_time)
            if m > 0:
                out.append({'date': day, 'start': start, 'end': a.end_time, 'free': m, 'cursor': start})
    return out


def _advance(t, minutes):
    d = datetime.combine(date.today(), t) + timedelta(minutes=minutes)
    return d.time()


def analyse(items, availability, today=None, now=None):
    now = now or timezone.localtime()
    today = today or now.date()
    open_items = [i for i in items if i.completion_status in OPEN]
    problems, blocks = [], []

    sized = [i for i in open_items if i.estimated_minutes]
    for i in open_items:
        if not i.estimated_minutes:
            problems.append({'kind': 'missing_duration', 'item_id': str(i.pk), 'message': f'"{i.title}" has no estimated duration, so it cannot be scheduled.'})
        if i.due_date and i.due_date < today:
            problems.append({'kind': 'overdue', 'item_id': str(i.pk), 'message': f'"{i.title}" was due on {i.due_date:%d %b %Y} and is not completed.'})
    if sized and not availability:
        problems.append({'kind': 'no_availability', 'item_id': None, 'message': 'No available study time has been entered, so no schedule can be suggested.'})

    slots = slots_from(availability, today, now)
    placed = {}
    order = sorted(sized, key=lambda i: (i.due_date is None, i.due_date or date.max, i.title))
    for item in order:
        remaining = item.estimated_minutes
        late = False
        for slot in slots:
            if remaining <= 0:
                break
            if slot['free'] <= 0 or (item.planned_start and slot['date'] < item.planned_start):
                continue
            take = min(remaining, slot['free'])
            start = slot['cursor']
            end = _advance(start, take)
            blocks.append({'date': slot['date'], 'start': start, 'end': end, 'minutes': take, 'item_id': str(item.pk), 'title': item.title})
            slot['cursor'], slot['free'] = end, slot['free'] - take
            remaining -= take
            if item.due_date and slot['date'] > item.due_date:
                late = True
        placed[item.pk] = (remaining, late)
        if remaining > 0 and availability:
            problems.append({'kind': 'unscheduled', 'item_id': str(item.pk),
                             'message': f'"{item.title}": {remaining} minutes do not fit in the next {HORIZON_DAYS} days of available time.'})
        elif late:
            problems.append({'kind': 'late', 'item_id': str(item.pk),
                             'message': f'"{item.title}" cannot be finished by its due date {item.due_date:%d %b %Y} with the time you have entered.'})
        if item.planned_end and item.due_date and item.planned_end > item.due_date:
            problems.append({'kind': 'planned_after_due', 'item_id': str(item.pk), 'message': f'"{item.title}" is planned to end after its due date.'})

    # Overloaded periods: required minutes of tasks due by a date versus the time available up to that date.
    all_slots = slots_from(availability, today, now)
    overloaded, required = [], 0
    for due in sorted({i.due_date for i in sized if i.due_date and i.due_date >= today}):
        required = sum(i.estimated_minutes for i in sized if i.due_date and i.due_date <= due)
        available = sum(_minutes(s['start'], s['end']) for s in all_slots if s['date'] <= due)
        if availability and required > available:
            overloaded.append({'due_date': due, 'required_minutes': required, 'available_minutes': available, 'shortfall_minutes': required - available})
    return {'blocks': blocks, 'problems': problems, 'overloaded_periods': overloaded,
            'outstanding': [str(i.pk) for i in open_items]}


def study_suggestions(marks, existing_items, today=None):
    """FR-76: an upcoming assessment that the student entered without a mark, and with no matching study task, gets a suggested task.
    `marks` are AssessmentMark rows with `student_course__course_offering__course` loaded."""
    from django.utils import timezone
    today = today or date.today()
    covered = {(i.offering_id, i.due_date) for i in existing_items if i.completion_status != 'cancelled'}
    out = []
    for m in marks:
        if m.mark is not None or m.due_at is None:
            continue
        due = timezone.localtime(m.due_at).date()
        offering = m.student_course.course_offering
        code, name = offering.course.course_code, m.assessment_type.capitalize()
        if today <= due <= today + timedelta(days=SUGGESTION_DAYS) and (offering.pk, due) not in covered:
            out.append({'title': f'Prepare for {name.lower()}', 'course_code': code, 'offering_id': str(offering.pk),
                        'due_date': due, 'reason': f'The {name.lower()} of {code} is due on {due:%d %b %Y}.'})
    return out

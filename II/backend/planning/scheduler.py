"""Suggested study schedule and plan checks (FR-59 to FR-61). Deterministic rules, no prediction.

The schedule fills the student's weekly availability with the open tasks, earliest assessment first. A task with a deadline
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


def rest_warnings(availability, resting_hours, class_minutes):
    """Days on which the class time and the study slots leave less than the resting time the student stated (FR-71)."""
    if resting_hours is None:
        return []
    names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    out = []
    for day in range(1, 8):
        busy = sum(_minutes(a.start_time, a.end_time) for a in availability if a.day_of_week == day) + class_minutes.get(day, 0)
        free = 24 * 60 - busy
        if busy and free < float(resting_hours) * 60:
            out.append(f'On {names[day - 1]} your classes and study times leave {free / 60:.1f} hours, less than the {float(resting_hours):g} hours of rest you stated.')
    return out


def analyse(items, availability, deadlines=None, at_risk=(), today=None, now=None, difficulty=None):
    """`deadlines` maps a student course id to its nearest upcoming student-entered assessment date. `at_risk` holds course ids
    that a stored prediction marks as at risk; they go first among tasks with the same deadline (none until a model is approved)."""
    now = now or timezone.localtime()
    today = today or now.date()
    deadlines = deadlines or {}
    difficulty = difficulty or {}
    open_items = [i for i in items if i.item_status in OPEN]
    problems, blocks = [], []

    def due_of(i):
        return deadlines.get(i.student_course_id)

    if open_items and not availability:
        problems.append({'kind': 'no_availability', 'item_id': None, 'message': 'No available study time has been entered, so no schedule can be suggested.'})
    for i in open_items:
        due = due_of(i)
        if due and due < today:
            problems.append({'kind': 'overdue', 'item_id': str(i.pk), 'message': f'"{i.task}" is for an assessment that was due on {due:%d %b %Y}.'})

    slots = slots_from(availability, today, now)
    order = sorted(open_items, key=lambda i: (due_of(i) is None, due_of(i) or date.max, i.student_course_id not in at_risk,
                                              -difficulty.get(i.student_course_id, 0), i.planned_start, i.task))
    for item in order:
        remaining, late, due = item.duration_minutes, False, due_of(item)
        not_before = timezone.localtime(item.planned_start).date()
        for slot in slots:
            if remaining <= 0:
                break
            if slot['free'] <= 0 or slot['date'] < not_before:
                continue
            take = min(remaining, slot['free'])
            start = slot['cursor']
            end = _advance(start, take)
            blocks.append({'date': slot['date'], 'start': start, 'end': end, 'minutes': take, 'item_id': str(item.pk), 'title': item.task})
            slot['cursor'], slot['free'] = end, slot['free'] - take
            remaining -= take
            if due and slot['date'] > due:
                late = True
        if remaining > 0 and availability:
            problems.append({'kind': 'unscheduled', 'item_id': str(item.pk),
                             'message': f'"{item.task}": {remaining} minutes do not fit in the next {HORIZON_DAYS} days of available time.'})
        elif late:
            problems.append({'kind': 'late', 'item_id': str(item.pk),
                             'message': f'"{item.task}" cannot be finished by the assessment on {due:%d %b %Y} with the time you have entered.'})

    # Overloaded periods: required minutes of tasks with a deadline by a date versus the time available up to that date.
    all_slots = slots_from(availability, today, now)
    overloaded = []
    for due in sorted({due_of(i) for i in open_items if due_of(i) and due_of(i) >= today}):
        required = sum(i.duration_minutes for i in open_items if due_of(i) and due_of(i) <= due)
        available = sum(_minutes(s['start'], s['end']) for s in all_slots if s['date'] <= due)
        if availability and required > available:
            overloaded.append({'due_date': due, 'required_minutes': required, 'available_minutes': available, 'shortfall_minutes': required - available})
    return {'blocks': blocks, 'problems': problems, 'overloaded_periods': overloaded,
            'outstanding': [str(i.pk) for i in open_items]}


def study_suggestions(marks, existing_items, today=None):
    """FR-60: an upcoming assessment that the student entered without a mark, for a course that has no open study task starting on or
    before it, gets a suggested task. `marks` are AssessmentMark rows with `student_course__course_offering__course` loaded."""
    today = today or date.today()
    out = []
    for m in marks:
        if m.mark is not None or m.due_at is None:
            continue
        due = timezone.localtime(m.due_at).date()
        course = m.student_course
        name = m.assessment_type.capitalize()
        covered = any(i.student_course_id == course.pk and i.item_status in OPEN and timezone.localtime(i.planned_start).date() <= due
                      for i in existing_items)
        if today <= due <= today + timedelta(days=SUGGESTION_DAYS) and not covered:
            code = course.course_offering.course.course_code
            out.append({'task': f'Prepare for {name.lower()}', 'course_code': code, 'student_course_id': str(course.pk),
                        'due_date': due, 'reason': f'The {name.lower()} of {code} is due on {due:%d %b %Y}.'})
    return out

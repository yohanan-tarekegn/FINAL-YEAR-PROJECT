"""Workload advice: which courses to keep, which to drop and which easier course to add (FR-62 to FR-69, Table 4.7).

Deterministic rules, no prediction needed (a stored at-risk result only breaks ties). The app never adds or drops a course: it
suggests, and the student does it through the registration procedure of the university (FR-69). The limits come from
settings.ACADEMIC_RULES; a limit that is not configured is not checked and the result says so.

When a limit is passed and the add and drop period is open, the checks are applied in order to each possible drop and each possible
added course; when a check fails the next course is tried:
  1 the add and drop period is still open            2 the course to drop delays the fewest later courses
  3 the added course is easier, offered in the same semester and in the curriculum of the student
  4 its prerequisites are passed                    5 the credit hours stay within the minimum and maximum
  6 its class and examination times do not overlap with the other courses
If no change is possible, the advice is a study plan for the semester."""
from academic.models import CourseOffering, CurriculumCourse, Prerequisite, ScheduleEvent, StudentCourse
from accounts import academic_rules as cfg
from students import records

RULE_VERSION = 'workload-rules-1'
RANK = {'easy': 1, 'medium': 2, 'hard': 3}
NOTICE = 'Courses are added and dropped only through the registration procedure of the university. This page only suggests.'
HEAVY = {0: 'acceptable', 1: 'heavy', 2: 'too_heavy'}


def _overlap(a, b):
    return a.starts_at < b.ends_at and b.starts_at < a.ends_at


def _events(offering_id):
    return list(ScheduleEvent.objects.filter(course_offering_id=offering_id).exclude(event_type=ScheduleEvent.SEMESTER_DATE))


def analyse(student, period, today, at_risk_courses=()):
    """Returns the load level, the suggestions and the reasons. `at_risk_courses` holds course ids a stored estimate marks at risk."""
    regs = list(StudentCourse.objects.filter(student=student, course_offering__academic_period=period)
                .exclude(course_status=StudentCourse.DROPPED).select_related('course_offering__course'))
    curriculum = {c.course_id: c for c in CurriculumCourse.objects.filter(curriculum_version_id=student.curriculum_version_id).select_related('course')}
    label = lambda course_id: (curriculum[course_id].difficulty_label if course_id in curriculum else '') or ''  # noqa: E731
    out = {'rule_version': RULE_VERSION, 'notice': NOTICE, 'suggestions': [], 'warnings': [], 'notes': []}

    total = sum(float(r.course_offering.course.credit_hours) for r in regs)
    hard = [r for r in regs if label(r.course_offering.course_id) == 'hard']
    unlabelled = [r for r in regs if label(r.course_offering.course_id) not in RANK]
    dmax, cmax, cmin = cfg.difficult_courses_max(), cfg.workload_max_credits(), cfg.workload_min_credits()
    too_many_hard = dmax is not None and len(hard) > dmax
    too_many_credits = cmax is not None and total > float(cmax)
    too_few_credits = cmin is not None and total < float(cmin)
    out.update(difficult_count=len(hard), difficult_limit=dmax, total_credits=total, load_level=HEAVY[too_many_hard + too_many_credits],
               below_minimum=too_few_credits)
    if dmax is None:
        out['notes'].append('The number of difficult courses allowed has not been configured, so difficult courses are not counted as a concern.')
    if unlabelled:
        out['notes'].append('The department has not labelled: ' + ', '.join(sorted(r.course_offering.course.course_code for r in unlabelled))
                            + '. These courses are not counted as difficult.')
    deadline = period.add_drop_deadline
    out['add_drop_deadline'], out['add_drop_open'] = deadline, bool(deadline and today <= deadline)

    if not (too_many_hard or too_many_credits):
        out['outcome'] = 'no_change_needed'
        out['advice'] = 'The number of difficult courses and the credit hours are within the limits. No course change is suggested.'
        return out
    problem = []
    if too_many_hard:
        problem.append(f'{len(hard)} difficult courses are taken together (the limit is {dmax})')
    if too_many_credits:
        problem.append(f'{total:g} credit hours are taken (the limit is {float(cmax):g})')
    out['problem'] = '; '.join(problem)

    if deadline is None:
        out['outcome'] = 'deadline_missing'
        out['notes'].append('The last day to add or drop a course has not been entered for this semester, so no course change is suggested.')
    elif not out['add_drop_open']:
        out['outcome'] = 'period_closed'
    if 'outcome' in out:
        out['advice'] = ('Keep your courses and follow a study plan that gives the difficult courses more time. '
                         + ('The add and drop period has ended.' if deadline else ''))
        return out

    # Steps 2 to 6
    passed = {c['course_code'] for c in records.progress(student)['courses'] if c['status'] == 'completed'}
    if cfg.pass_threshold() is None:
        out['notes'].append('Prerequisites cannot be checked until the approved pass mark is entered, so no course is suggested to add.')
    taken = {r.course_offering.course_id for r in StudentCourse.objects.filter(student=student).exclude(course_status=StudentCourse.DROPPED)}
    later = lambda course_id: sorted({p.course.course_code for p in Prerequisite.objects.filter(prerequisite_course_id=course_id)  # noqa: E731
                                      if p.course_id in curriculum and p.course_id not in taken})
    pool = hard if too_many_hard else regs
    drops = sorted((r for r in pool if r.course_status != StudentCourse.COMPLETED),
                   key=lambda r: (len(later(r.course_offering.course_id)), r.course_offering.course_id not in at_risk_courses,
                                  -float(r.course_offering.course.credit_hours), r.course_offering.course.course_code))
    found = None
    for drop in drops:
        dropped = drop.course_offering.course
        others = [r for r in regs if r.pk != drop.pk]
        other_events = [e for r in others for e in _events(r.course_offering_id)]
        candidates = (CourseOffering.objects.filter(academic_period=period, course_id__in=list(curriculum)).select_related('course')
                      .exclude(course_id__in=taken).order_by('course__course_code'))
        for offer in sorted(candidates, key=lambda o: (RANK.get(label(o.course_id), 9), o.course.course_code)):
            rank = RANK.get(label(offer.course_id))
            if rank is None or rank >= RANK.get(label(dropped.pk), 9) or cfg.pass_threshold() is None:
                continue                                              # 3 easier, in the curriculum, labelled
            if any(p.prerequisite_course.course_code not in passed
                   for p in Prerequisite.objects.filter(course=offer.course).select_related('prerequisite_course')):
                continue                                              # 4 prerequisites passed
            new_total = total - float(dropped.credit_hours) + float(offer.course.credit_hours)
            if (cmax is not None and new_total > float(cmax)) or (cmin is not None and new_total < float(cmin)):
                continue                                              # 5 credit limits
            mine = _events(offer.pk)
            if not mine or any(_overlap(a, b) for a in mine for b in other_events):
                continue                                              # 6 no overlap; a course without a published timetable cannot be checked
            found = (drop, offer, new_total)
            break
        if found:
            break

    if found is None:
        out['outcome'] = 'no_change_possible'
        out['advice'] = ('No course change is possible that keeps the prerequisites, the credit limits and the timetable in order. '
                         'Keep your courses and follow a study plan that gives the difficult courses more time.')
        return out
    drop, offer, new_total = found
    dropped = drop.course_offering.course
    blocked = later(dropped.pk)
    for r in regs:
        if r.pk == drop.pk:
            reason = (f'{len(hard)} difficult courses are taken together, and no later course requires it.' if too_many_hard and not blocked
                      else f'{problem[0][0].upper()}{problem[0][1:]}; it delays the fewest later courses.' if not blocked
                      else 'Every choice delays a later course; this one delays the fewest.')
            out['suggestions'].append({'action': 'drop', 'offering_id': str(r.course_offering_id), 'course_code': dropped.course_code,
                                       'title': dropped.title, 'difficulty': label(dropped.pk), 'reason': reason + ' Take it when it is next offered.'})
        else:
            needed = later(r.course_offering.course_id)
            out['suggestions'].append({'action': 'keep', 'offering_id': str(r.course_offering_id), 'course_code': r.course_offering.course.course_code,
                                       'title': r.course_offering.course.title, 'difficulty': label(r.course_offering.course_id),
                                       'reason': f'A later course requires it ({", ".join(needed)}).' if needed else
                                       ('It does not add to the problem.' if label(r.course_offering.course_id) != 'hard' else 'It stays within the limit.')})
    out['suggestions'].append({'action': 'add', 'offering_id': str(offer.pk), 'course_code': offer.course.course_code, 'title': offer.course.title,
                               'difficulty': label(offer.course_id),
                               'reason': f'Easier, offered this semester, its prerequisites are passed, and the credit hours stay at {new_total:g}.'})
    if blocked:
        out['warnings'].append(f'Dropping {dropped.course_code} would delay later courses that require it: {", ".join(blocked)}.')
    out['outcome'] = 'change_suggested'
    out['advice'] = f'Drop {dropped.course_code} and take it when it is next offered; add {offer.course.course_code} in its place.'
    return out

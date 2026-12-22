"""Rule-based guidance for the student Advising page (SUC-006, FR-59 to FR-67). No AI and nothing is stored.

Every answer is computed from the student's own official records and the verified curriculum. Where a rule or a record is
missing, or the question is not one of the supported topics, the answer is a referral to the assigned advisor instead of a
guess. Each answer lists the rules and records it relied on (FR-66).
"""
from datetime import date

from academic.models import Prerequisite
from students import records
from .models import AdvisorAssignment

TOPICS = [
    ('outstanding', 'Outstanding courses and programme requirements'),
    ('prerequisites', 'Prerequisites for my outstanding courses'),
    ('repeats', 'Failed and repeated courses'),
    ('progress', 'My progress toward graduation'),
    ('other', 'Another question'),
]


def current_advisor(student, today=None):
    today = today or date.today()
    a = (AdvisorAssignment.objects.filter(student=student, assigned_from__lte=today)
         .filter(assigned_to__isnull=True) | AdvisorAssignment.objects.filter(student=student, assigned_from__lte=today, assigned_to__gte=today))
    return a.select_related('advisor_staff__user').order_by('-assigned_from').first()


def _refer(reason, advisor):
    return {'needed': True, 'reason': reason, 'advisor_name': advisor.advisor_staff.user.full_name if advisor else None}


def build(student, topic):
    advisor = current_advisor(student)
    titles = dict(TOPICS)
    if topic not in titles:
        raise ValueError('Choose one of the listed topics.')
    out = {'topic': topic, 'title': titles[topic], 'findings': [], 'basis': [], 'referral': {'needed': False}}
    if topic == 'other':
        out['findings'].append('This question needs a person. Your advisor can answer it.')
        out['referral'] = _refer('Questions outside the listed topics are answered by your advisor.', advisor)
        return out
    p = records.progress(student)
    if not p['curriculum']:
        out['findings'].append('A verified curriculum has not been assigned to your record yet, so requirements cannot be checked.')
        out['referral'] = _refer('No verified curriculum is assigned to your record.', advisor)
        return out
    out['basis'].append(f"Curriculum version: {p['curriculum']['version_name']}.")
    rule_ok = p['pass_rule_configured']
    out['basis'].append('Your official final results are compared with the approved pass mark.' if rule_ok
                        else 'The approved pass mark has not been entered in the system, so passed and failed courses cannot be decided.')
    courses = p['courses']

    if topic == 'outstanding':
        todo = [c for c in courses if c['status'] == 'outstanding']
        out['findings'] += [f"{c['course_code']} {c['course_title']} ({c['credit_hours']:g} credits)" for c in todo] or \
            ['Every course in your curriculum is completed, in progress, or has a recorded result.']
        out['basis'].append('A course is outstanding when you have no registration or result for it.')
        if not rule_ok:
            out['referral'] = _refer('Without the approved pass mark, failed courses cannot be identified.', advisor)
    elif topic == 'prerequisites':
        if not rule_ok:
            out['findings'].append('Prerequisites cannot be checked until the approved pass mark is entered.')
            out['referral'] = _refer('Prerequisite checks need the approved pass mark.', advisor)
            return out
        done = {c['course_code'] for c in courses if c['status'] == 'completed'}
        unverified = False
        for c in (c for c in courses if c['status'] in ('outstanding', 'failed')):
            reqs = list(Prerequisite.objects.filter(course__course_code=c['course_code']).select_related('prerequisite_course'))
            if any(not r.is_verified for r in reqs):
                unverified = True
                out['findings'].append(f"{c['course_code']}: its prerequisites are not verified yet.")
                continue
            if not reqs:
                continue
            missing = [r.prerequisite_course.course_code for r in reqs if r.prerequisite_course.course_code not in done]
            out['findings'].append(f"{c['course_code']}: " + ('prerequisites met.' if not missing else 'still needs ' + ', '.join(missing) + '.'))
        if not out['findings']:
            out['findings'].append('None of your outstanding courses has a verified prerequisite.')
        out['basis'].append('Only verified prerequisites are checked.')
        if unverified:
            out['referral'] = _refer('Some prerequisites have not been verified against approved curriculum documents.', advisor)
    elif topic == 'repeats':
        if not rule_ok:
            out['findings'].append('Failed courses cannot be identified until the approved pass mark is entered.')
            out['referral'] = _refer('This needs the approved pass mark.', advisor)
            return out
        failed = [c for c in courses if c['status'] == 'failed']
        out['findings'] += [f"{c['course_code']} {c['course_title']}: failed, attempts so far {c['attempts']}. It must be repeated." for c in failed] or \
            ['You have no course that is currently failed.']
        repeated = [c for c in courses if c['attempts'] > 1 and c['status'] == 'completed']
        out['findings'] += [f"{c['course_code']}: completed after {c['attempts']} attempts." for c in repeated]
        out['basis'].append('Each attempt is kept as a separate record; earlier attempts are never overwritten.')
        if failed:
            out['referral'] = _refer('Your advisor can help plan when to repeat a failed course.', advisor)
    elif topic == 'progress':
        if not rule_ok:
            out['findings'].append('Credits completed cannot be counted until the approved pass mark is entered.')
            out['referral'] = _refer('This needs the approved pass mark.', advisor)
            return out
        t = p['totals']
        done = t.get('completed', {}).get('credits', 0)
        now = t.get('in_progress', {}).get('credits', 0)
        out['findings'] += [f"Completed: {done:g} of {p['required_credits']:g} required credits.", f'In progress this semester: {now:g} credits.',
                            f"Not yet completed: {p['required_credits'] - done - now:g} credits."]
        out['basis'].append('The system lists the credits; it does not judge whether you are delayed. Your advisor decides that.')
        out['referral'] = _refer('Possible progression or graduation delays are judged by your advisor.', advisor)
    return out

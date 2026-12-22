"""Aggregated reports (FR-77 to FR-85). Nothing here is stored: each report is computed from official records when asked.
Department reports contain counts and averages only, never names or student numbers, because the documentation allows
identifiable information only where institutionally authorized and that authorization is not defined yet.
Estimates are never mixed into these figures."""
from collections import defaultdict
from decimal import Decimal

from academic.models import AcademicPeriod, Course, CourseResult, Programme, Registration, SemesterSummary, Student
from accounts.config_settings import number_setting, pass_threshold
from predictions.models import ModelVersion

ACTIVE = ('recorded', 'registered', 'completed')


def avg(values, places=2):
    values = [Decimal(v) for v in values if v is not None]
    return round(float(sum(values) / len(values)), places) if values else None


def dept_scope(department, params):
    """Students and registrations of one department, optionally narrowed by period, programme and course."""
    students = Student.objects.filter(programme__department=department)
    regs = Registration.objects.filter(student__in=students, registration_status__in=ACTIVE).select_related('offering__course', 'offering__academic_period')
    summaries = SemesterSummary.objects.filter(student__in=students).select_related('academic_period')
    if params.get('programme'):
        students = students.filter(programme_id=params['programme'])
        regs = regs.filter(student__in=students)
        summaries = summaries.filter(student__in=students)
    if params.get('period'):
        regs = regs.filter(offering__academic_period_id=params['period'])
        summaries = summaries.filter(academic_period_id=params['period'])
    if params.get('course'):
        regs = regs.filter(offering__course_id=params['course'])
    return students, regs, summaries


def table(title, columns, rows, note=None):
    return {'title': title, 'columns': columns, 'rows': rows, 'note': note}


def registrations_report(department, params):
    _, regs, _ = dept_scope(department, params)
    threshold = pass_threshold()
    results = {r.registration_id: r for r in CourseResult.objects.filter(registration__in=regs)}
    groups = defaultdict(list)
    for r in regs:
        groups[(r.offering.academic_period.label, r.offering.course.course_code, r.offering.course.course_title)].append(r)
    rows = []
    for (period, code, title), rs in sorted(groups.items()):
        res = [results[r.pk] for r in rs if r.pk in results]
        passed = sum(1 for x in res if x.grade_points is not None and threshold is not None and x.grade_points >= threshold) if threshold is not None else None
        rows.append([period, code, title, len(rs), len(res), avg(x.total_score for x in res), passed])
    note = None if threshold is not None else 'The pass mark is not configured, so passed counts are not shown.'
    return table('Course registrations and performance', ['Period', 'Course', 'Title', 'Registered', 'Results finalized', 'Average total score', 'Passed'], rows, note)


def programmes_report(department, params):
    students, _, summaries = dept_scope(department, params)
    latest = {}
    for s in summaries.order_by('academic_period__start_date'):
        latest[s.student_id] = s
    rows = []
    for p in Programme.objects.filter(department=department).order_by('programme_code'):
        if params.get('programme') and str(p.pk) != params['programme']:
            continue
        ids = list(students.filter(programme=p).values_list('pk', flat=True))
        mine = [latest[i] for i in ids if i in latest]
        rows.append([p.programme_code, p.programme_name, len(ids), len(mine), avg(s.cumulative_gpa for s in mine), avg((s.semester_credits for s in mine), 1)])
    return table('Programme summary', ['Code', 'Programme', 'Students', 'With a recorded semester', 'Average cumulative GPA (latest)', 'Average credits (latest semester)'], rows)


def workload_report(department, params):
    _, _, summaries = dept_scope(department, params)
    limit = number_setting('workload_max_credits')
    by = defaultdict(list)
    for s in summaries:
        by[s.academic_period].append(s)
    rows = []
    for period in sorted(by, key=lambda p: p.start_date):
        ss = by[period]
        over = sum(1 for s in ss if s.semester_credits > limit) if limit is not None else None
        rows.append([period.label, len(ss), avg((s.semester_credits for s in ss), 1), float(max(s.semester_credits for s in ss)), over])
    note = None if limit is not None else 'The credit limit is not configured, so students above it are not counted.'
    return table('Academic workload', ['Period', 'Students', 'Average credits', 'Highest credits', 'Above the credit limit'], rows, note)


def monitoring_report(department, params):
    _, regs, summaries = dept_scope(department, params)
    results = CourseResult.objects.filter(registration__in=regs)
    by_period = defaultdict(lambda: {'gpas': [], 'students': set(), 'regs': 0, 'results': 0})
    for s in summaries:
        d = by_period[s.academic_period]
        d['gpas'].append(s.semester_gpa)
        d['students'].add(s.student_id)
    for r in regs:
        by_period[r.offering.academic_period]['regs'] += 1
    for r in results.select_related('registration__offering__academic_period'):
        by_period[r.registration.offering.academic_period]['results'] += 1
    rows = [[p.label, len(d['students']), avg(d['gpas']), d['regs'], d['results']] for p, d in sorted(by_period.items(), key=lambda kv: kv[0].start_date)]
    return table('Department performance trend', ['Period', 'Students with a summary', 'Average semester GPA', 'Registrations', 'Results finalized'], rows)


def prediction_evaluation_report(department, params):
    """FR-80: evaluation summaries of approved model versions only. Empty until a model is approved."""
    rows = [[v.prediction_model.task_type, v.version_label, v.created_at.date().isoformat(), str(v.evaluation_summary) if v.evaluation_summary else 'not recorded']
            for v in ModelVersion.objects.filter(is_approved=True).select_related('prediction_model').order_by('-created_at')]
    note = None if rows else 'No prediction model has been approved yet, so there is nothing to evaluate.'
    return table('Prediction evaluation', ['Task', 'Model version', 'Created', 'Evaluation summary'], rows, note)


DEPARTMENT_REPORTS = {
    'registrations': registrations_report, 'programmes': programmes_report, 'workload': workload_report,
    'monitoring': monitoring_report, 'prediction-evaluation': prediction_evaluation_report,
}


def department_filters(department):
    return {
        'periods': [{'id': str(p.pk), 'label': p.label} for p in AcademicPeriod.objects.order_by('-start_date')],
        'programmes': [{'id': str(p.pk), 'label': f'{p.programme_code}, {p.programme_name}'} for p in Programme.objects.filter(department=department).order_by('programme_code')],
        'courses': [{'id': str(c.pk), 'label': f'{c.course_code}, {c.course_title}'}
                    for c in Course.objects.filter(curriculum_rows__curriculum_version__programme__department=department).distinct().order_by('course_code')],
    }


# ---- Placement personnel (aggregated; no student identifiers) ----
def placement_cycle_report(params):
    from django.db.models import Count
    from placement.models import EligibilityEvaluation, PlacementCycle, PlacementDecision, StudentFieldSelection
    cycles = PlacementCycle.objects.order_by('-academic_year', 'cycle_name')
    if params.get('cycle'):
        cycles = cycles.filter(pk=params['cycle'])
    rows = []
    for c in cycles:
        for stage in ('stage_one', 'stage_two'):
            ev = EligibilityEvaluation.objects.filter(placement_cycle=c, stage=stage)
            dec = PlacementDecision.objects.filter(evaluation__in=ev)
            counts = {d['decision_status']: d['n'] for d in dec.values('decision_status').annotate(n=Count('pk'))}
            rows.append([c.cycle_name, stage.replace('_', ' '), ev.count(), ev.filter(evaluation_status='blocked').count(), ev.filter(evaluation_status='completed').count(),
                         counts.get('approved', 0), counts.get('not_approved', 0), counts.get('deferred', 0),
                         StudentFieldSelection.objects.filter(placement_cycle=c).count() if stage == 'stage_one' else None])
    return table('Placement cycle summary', ['Cycle', 'Stage', 'Evaluations', 'Blocked', 'Completed', 'Approved', 'Not approved', 'Deferred', 'Recorded field selections'], rows,
                 'System advice is counted as evaluations. Official decisions are counted separately.')


def placement_fields_report(params):
    from django.db.models import Count
    from placement.models import AcademicField, StudentPreference
    rows = []
    qs = AcademicField.objects.select_related('placement_cycle').order_by('placement_cycle__academic_year', 'field_code')
    if params.get('cycle'):
        qs = qs.filter(placement_cycle_id=params['cycle'])
    for f in qs:
        prefs = StudentPreference.objects.filter(field=f)
        first = prefs.filter(preference_rank=1).count()
        rows.append([f.placement_cycle.cycle_name, f.field_code, f.field_name, prefs.count(), first, f.selections.count()])
    return table('Field preferences', ['Cycle', 'Code', 'Field', 'Students who ranked it', 'First choice', 'Officially selected'], rows)


PLACEMENT_REPORTS = {'cycles': lambda params: placement_cycle_report(params), 'fields': lambda params: placement_fields_report(params)}

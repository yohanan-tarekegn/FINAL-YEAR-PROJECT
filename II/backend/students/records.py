"""Read-only views of a student's official records. Nothing here reads the prediction tables."""
from collections import defaultdict
from decimal import Decimal, InvalidOperation

from academic.models import (AcademicPeriod, Assessment, AssessmentResult, CourseResult, CurriculumCourse,
                             Prerequisite, Registration, SemesterSummary)
from accounts.models import SystemConfiguration

HISTORY_STATUSES = ['registered', 'completed', 'withdrawn']  # recorded and rejected entries are not history


def pass_threshold():
    """Minimum grade points to pass, or None while the approved rule has not been configured."""
    row = SystemConfiguration.objects.filter(configuration_key=SystemConfiguration.PASS_GRADE_POINTS).first()
    try:
        return Decimal(row.configuration_value) if row else None
    except InvalidOperation:
        return None


def _f(value):
    return None if value is None else float(value)


def profile(student):
    user, programme = student.user, student.programme
    return {
        'full_name': user.full_name, 'username': user.username, 'email': user.email,
        'student_number': student.student_number, 'admission_year': student.admission_year,
        'academic_status': student.academic_status, 'programme_name': programme.programme_name,
        'programme_code': programme.programme_code, 'department_name': programme.department.department_name,
        'curriculum_version': student.curriculum_version.version_name if student.curriculum_version_id else None,
    }


def records(student):
    regs = list(Registration.objects.filter(student=student, registration_status__in=HISTORY_STATUSES)
                .select_related('offering__course', 'offering__academic_period')
                .order_by('offering__course__course_title', 'attempt_number'))
    offering_ids = {r.offering_id for r in regs}
    assessments = defaultdict(list)
    for a in Assessment.objects.filter(offering_id__in=offering_ids).order_by('due_date', 'title'):
        assessments[a.offering_id].append(a)
    scores = {(x.registration_id, x.assessment_id): x.score for x in AssessmentResult.objects.filter(registration__in=regs)}
    finals = {c.registration_id: c for c in CourseResult.objects.filter(registration__in=regs)}
    summaries = {s.academic_period_id: s for s in SemesterSummary.objects.filter(student=student)}

    periods = {}
    for r in regs:
        p = r.offering.academic_period
        entry = periods.setdefault(p.pk, {'period': p, 'courses': []})
        result = finals.get(r.registration_id)
        entry['courses'].append({
            'registration_id': str(r.registration_id), 'course_code': r.offering.course.course_code,
            'course_title': r.offering.course.course_title, 'credit_hours': float(r.offering.course.credit_hours),
            'attempt_number': r.attempt_number, 'registration_status': r.registration_status,
            'assessments': [{'title': a.title, 'weight': float(a.weight), 'score': _f(scores.get((r.registration_id, a.assessment_id)))}
                            for a in assessments[r.offering_id]],
            'final_result': None if result is None else {
                'letter_grade': result.letter_grade, 'grade_points': _f(result.grade_points),
                'total_score': _f(result.total_score), 'result_status': result.result_status,
                'finalized_at': result.finalized_at.isoformat()},
        })
    out = []
    for entry in sorted(periods.values(), key=lambda e: e['period'].start_date, reverse=True):
        p, s = entry['period'], summaries.get(entry['period'].pk)
        out.append({
            'label': p.label, 'status': p.status, 'courses': entry['courses'],
            'summary': None if s is None else {
                'semester_credits': _f(s.semester_credits), 'semester_gpa': _f(s.semester_gpa),
                'cumulative_gpa': _f(s.cumulative_gpa), 'source': s.source},
        })
    return {'periods': out}


def courses(student):
    if not student.curriculum_version_id:
        return {'curriculum': None, 'courses': []}
    rows = list(CurriculumCourse.objects.filter(curriculum_version_id=student.curriculum_version_id)
                .select_related('course').order_by('recommended_year', 'recommended_semester', 'course__course_code'))
    prereqs = defaultdict(list)  # only rules confirmed from approved curriculum documents are shown
    for p in Prerequisite.objects.filter(course__in=[r.course_id for r in rows], is_verified=True).select_related('prerequisite_course'):
        prereqs[p.course_id].append({'course_code': p.prerequisite_course.course_code,
                                     'course_title': p.prerequisite_course.course_title})
    open_ids = set(Registration.objects.filter(
        student=student, offering__academic_period__status=AcademicPeriod.OPEN, registration_status='registered',
    ).values_list('offering__course_id', flat=True))
    return {
        'curriculum': {'version_name': student.curriculum_version.version_name},
        'courses': [{
            'course_code': r.course.course_code, 'course_title': r.course.course_title,
            'credit_hours': float(r.course.credit_hours), 'description': r.course.description,
            'requirement_type': r.requirement_type, 'recommended_year': r.recommended_year,
            'recommended_semester': r.recommended_semester, 'prerequisites': prereqs[r.course_id],
            'registered_now': r.course_id in open_ids} for r in rows],
    }


def progress(student):
    """Classifies curriculum courses. Without a configured pass rule nothing is called passed or failed."""
    threshold = pass_threshold()
    if not student.curriculum_version_id:
        return {'pass_rule_configured': threshold is not None, 'curriculum': None, 'required_credits': None,
                'totals': {}, 'courses': []}
    rows = list(CurriculumCourse.objects.filter(curriculum_version_id=student.curriculum_version_id)
                .select_related('course').order_by('recommended_year', 'recommended_semester', 'course__course_code'))
    regs = defaultdict(list)
    for r in (Registration.objects.filter(student=student, registration_status__in=HISTORY_STATUSES)
              .select_related('offering__academic_period', 'course_result').order_by('attempt_number')):
        regs[r.offering.course_id].append(r)

    def final_of(reg):
        result = getattr(reg, 'course_result', None)
        return result if result and result.result_status == CourseResult.FINAL else None

    def passed(result):
        return threshold is not None and result.grade_points is not None and result.grade_points >= threshold

    courses_out, totals = [], defaultdict(lambda: {'courses': 0, 'credits': 0.0})
    for row in rows:
        attempts = regs.get(row.course_id, [])
        finals = [(a, final_of(a)) for a in attempts if final_of(a)]
        latest = attempts[-1] if attempts else None
        if threshold is None and finals:
            status = 'result_recorded'
        elif any(passed(f) for _, f in finals):
            status = 'completed'
        elif latest and latest.registration_status == 'registered' and latest.offering.academic_period.status == AcademicPeriod.OPEN and not final_of(latest):
            status = 'in_progress'
        elif finals:
            status = 'failed'
        else:
            status = 'outstanding'
        shown = finals[-1][1] if finals else None
        credits = float(row.course.credit_hours)
        totals[status]['courses'] += 1
        totals[status]['credits'] += credits
        courses_out.append({
            'course_code': row.course.course_code, 'course_title': row.course.course_title, 'credit_hours': credits,
            'requirement_type': row.requirement_type, 'recommended_year': row.recommended_year,
            'recommended_semester': row.recommended_semester, 'status': status, 'attempts': len(attempts),
            'letter_grade': shown.letter_grade if shown else None})
    return {
        'pass_rule_configured': threshold is not None,
        'curriculum': {'version_name': student.curriculum_version.version_name},
        'required_credits': float(sum(r.course.credit_hours for r in rows)),
        'totals': dict(totals), 'courses': courses_out,
    }

"""Builds the student dashboard. Official records and predictions are read from separate tables and
returned in separate fields: an estimate is never mixed into GPA, marks or credits."""
from collections import Counter, defaultdict

from django.utils import timezone

from accounts.config_settings import advanced_departments
from academic.models import (AcademicPeriod, Assessment, AssessmentResult, CurriculumCourse, Registration,
                             SemesterSummary)
from planning.models import StudyPlan, StudyPlanItem
from predictions.models import PredictionModel, PredictionResult, PredictionRun

SHOWN_REGISTRATION_STATUSES = ['registered', 'completed']
MAX_DEADLINES = 6


def advanced_features(student):
    # A student with no programme yet (first-year, Pre-Engineering) has no department, so no advanced features.
    enabled = student.programme is not None and student.programme.department.department_code in advanced_departments()
    return {'prediction': enabled, 'study_plan': enabled}


def _year_of_study(student, period):
    try:
        return f'Year {int(period.academic_year[:4]) - student.admission_year + 1}'
    except (ValueError, TypeError):
        return None


def _approved_results(task_type):
    return PredictionResult.objects.filter(
        prediction_run__status=PredictionRun.COMPLETED, prediction_run__model_version__is_approved=True,
        prediction_run__model_version__prediction_model__task_type=task_type)


def build(student):
    today = timezone.localdate()
    features = advanced_features(student)
    period = AcademicPeriod.objects.filter(status=AcademicPeriod.OPEN).order_by('-start_date').first()
    programme = student.programme

    data = {
        'student': {
            'student_number': student.student_number, 'programme_name': programme.programme_name if programme else None,
            'department_name': programme.department.department_name if programme else None, 'academic_status': student.academic_status,
            'year': _year_of_study(student, period) if period else None,
        },
        'period': {'academic_year': period.academic_year, 'semester': period.semester} if period else None,
        'features': features,
        'semester_summaries': [], 'cumulative_gpa': None, 'estimate': None,
        'progress': {'completed_credits': 0.0, 'registered_credits': 0.0, 'required_credits': None},
        'registrations': [], 'alerts': [], 'deadlines': [], 'study_plan': [],
    }

    # Official records (SemesterSummary): never filled from predictions.
    summaries = list(SemesterSummary.objects.filter(student=student).select_related('academic_period')
                     .order_by('academic_period__start_date'))
    data['semester_summaries'] = [{'label': s.academic_period.label, 'semester_gpa': float(s.semester_gpa)}
                                  for s in summaries if s.semester_gpa is not None]
    graded = [s for s in summaries if s.cumulative_gpa is not None]
    data['cumulative_gpa'] = float(graded[-1].cumulative_gpa) if graded else None
    data['progress']['completed_credits'] = float(sum(
        s.semester_credits for s in summaries if s.academic_period.status == AcademicPeriod.CLOSED))
    if student.curriculum_version_id:  # unverified curriculum: required credits stay null
        data['progress']['required_credits'] = float(sum(
            c.course.credit_hours for c in CurriculumCourse.objects.filter(
                curriculum_version_id=student.curriculum_version_id).select_related('course')))
    if period is None:
        return data

    regs = list(Registration.objects.filter(
        student=student, offering__academic_period=period, registration_status__in=SHOWN_REGISTRATION_STATUSES)
        .select_related('offering__course').order_by('offering__course__course_title'))
    reg_by_offering = {r.offering_id: r for r in regs}
    data['progress']['registered_credits'] = float(sum(r.offering.course.credit_hours for r in regs))

    assessments = list(Assessment.objects.filter(offering_id__in=reg_by_offering))
    scores = {(r.registration_id, r.assessment_id): r.score
              for r in AssessmentResult.objects.filter(registration__in=regs)}

    flagged = {}
    if features['prediction']:
        rows = (_approved_results(PredictionModel.COURSE).filter(prediction_run__registration__in=regs)
                .select_related('prediction_run').order_by('prediction_run__executed_at'))
        flagged = {row.prediction_run.registration_id: row for row in rows}  # latest run per registration wins
        estimate = (_approved_results(PredictionModel.SEMESTER)
                    .filter(prediction_run__student=student, prediction_run__academic_period=period,
                            prediction_run__registration__isnull=True, predicted_value__isnull=False)
                    .select_related('prediction_run__model_version').order_by('-prediction_run__executed_at').first())
        if estimate:
            run = estimate.prediction_run
            data['estimate'] = {
                'label': period.label, 'predicted_value': float(estimate.predicted_value),
                'prediction_time': run.prediction_time.date().isoformat(),
                'version_label': run.model_version.version_label, 'explanation_summary': estimate.explanation_summary or '',
            }

    by_offering = defaultdict(list)
    for a in assessments:
        by_offering[a.offering_id].append(a)
    for r in regs:
        assessed = [a for a in by_offering[r.offering_id] if (r.registration_id, a.assessment_id) in scores]
        warning = flagged.get(r.registration_id)
        data['registrations'].append({
            'registration_id': str(r.registration_id), 'course_code': r.offering.course.course_code,
            'course_title': r.offering.course.course_title, 'credit_hours': float(r.offering.course.credit_hours),
            'assessed': float(sum(a.weight for a in assessed)),
            'score': float(sum(scores[(r.registration_id, a.assessment_id)] for a in assessed)) if assessed else None,
            'is_early_warning': bool(warning and warning.is_early_warning),
        })

    upcoming = sorted(
        (a for a in assessments if a.due_date and a.due_date >= today
         and (reg_by_offering[a.offering_id].registration_id, a.assessment_id) not in scores),
        key=lambda a: (a.due_date, a.title))
    per_day = Counter(a.due_date for a in upcoming)
    titles = {r.offering_id: r.offering.course.course_title for r in regs}
    data['deadlines'] = [{'id': str(a.assessment_id), 'date': a.due_date.isoformat(), 'title': a.title,
                          'course': titles[a.offering_id], 'clash': per_day[a.due_date] > 1}
                         for a in upcoming[:MAX_DEADLINES]]

    for r in regs:  # advisory wording: a flag suggests a review, it is not a verdict
        w = flagged.get(r.registration_id)
        if w and w.is_early_warning:
            data['alerts'].append({
                'id': f'warn-{r.registration_id}', 'kind': 'warning',
                'title': f'{r.offering.course.course_title} may need a review',
                'reason': w.explanation_summary or 'An estimate suggests a review. It is not an official result.',
                'action': 'See the estimate', 'to': '/student/predictions'})
    for day in [d for d, n in sorted(per_day.items()) if n > 1][:3]:
        same = [a for a in upcoming if a.due_date == day]
        data['alerts'].append({
            'id': f'clash-{day.isoformat()}', 'kind': 'conflict', 'title': f'{len(same)} deadlines on {day.day} {day:%B}',
            'reason': ', '.join(f'{a.title} ({titles[a.offering_id]})' for a in same) + ' are due the same day.',
            'action': 'Open workload', 'to': '/student/workload'})

    if features['study_plan']:
        plan = StudyPlan.objects.filter(student=student, academic_period=period, status=StudyPlan.ACTIVE).first()
        if plan:
            items = (StudyPlanItem.objects.filter(study_plan=plan).exclude(completion_status='cancelled')
                     .select_related('offering__course').order_by('due_date', 'title'))
            data['study_plan'] = [{
                'study_plan_item_id': str(i.study_plan_item_id), 'title': i.title,
                'course': i.offering.course.course_title if i.offering else None,
                'estimated_minutes': i.estimated_minutes, 'completion_status': i.completion_status} for i in items]
    return data

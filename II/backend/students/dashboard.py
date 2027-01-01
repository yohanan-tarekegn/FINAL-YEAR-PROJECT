"""Builds the student dashboard. What the student entered and the predictions are read from separate tables and
returned in separate fields: an estimate is never mixed into GPA, marks or credits."""
from collections import Counter, defaultdict

from django.utils import timezone

from academic.models import AcademicPeriod, AssessmentMark, CurriculumCourse, SemesterResult, StudentCourse
from planning.models import StudyPlan, StudyPlanItem
from predictions.features import FEATURE_TEXT
from predictions.models import PredictionModel, PredictionResult

MAX_DEADLINES = 6


def advanced_features(student):
    # A student with no programme yet (first-year, Pre-Engineering) has no department. Study planning is for CS, IT and IS (v9);
    # predictions only where the department has prediction enabled (CS).
    has_programme = student.programme is not None
    return {'prediction': has_programme and student.programme.department.prediction_enabled, 'study_plan': has_programme}


def _year_of_study(student, period):
    try:
        return f'Year {int(period.academic_year[:4]) - student.admission_year + 1}'
    except (ValueError, TypeError):
        return None


def _approved_results(task_type):
    return PredictionResult.objects.filter(
        prediction_request__request_status='completed', prediction_request__model_version__is_approved=True,
        prediction_request__model_version__prediction_model__task_type=task_type)


def build(student):
    today = timezone.localdate()
    features = advanced_features(student)
    period = AcademicPeriod.objects.filter(status=AcademicPeriod.OPEN).order_by('-start_date').first()
    programme = student.programme

    data = {
        'student': {
            'student_number': student.student_number, 'programme_name': programme.name if programme else None,
            'department_name': programme.department.name if programme else None,
            'year': _year_of_study(student, period) if period else None,
        },
        'period': {'academic_year': period.academic_year, 'semester': period.semester} if period else None,
        'features': features,
        'semester_summaries': [], 'cumulative_gpa': None, 'estimate': None,
        'progress': {'completed_credits': 0.0, 'registered_credits': 0.0, 'required_credits': None},
        'registrations': [], 'alerts': [], 'deadlines': [], 'study_plan': [],
    }

    # Student-reported semester results: never filled from predictions.
    results = list(SemesterResult.objects.filter(student=student).select_related('academic_period')
                   .order_by('academic_period__start_date'))
    data['semester_summaries'] = [{'label': r.academic_period.label, 'semester_gpa': float(r.semester_gpa)} for r in results]
    graded = [r for r in results if r.cgpa is not None]
    data['cumulative_gpa'] = float(graded[-1].cgpa) if graded else None
    data['progress']['completed_credits'] = float(sum(r.credits_taken for r in results))
    if student.curriculum_version_id:  # unverified curriculum: required credits stay null
        data['progress']['required_credits'] = float(sum(
            c.course.credit_hours for c in CurriculumCourse.objects.filter(
                curriculum_version_id=student.curriculum_version_id).select_related('course')))
    if period is None:
        return data

    regs = list(StudentCourse.objects.filter(student=student, course_offering__academic_period=period)
                .exclude(course_status=StudentCourse.DROPPED).select_related('course_offering__course')
                .order_by('course_offering__course__title'))
    data['progress']['registered_credits'] = float(sum(r.course_offering.course.credit_hours for r in regs))
    marks = list(AssessmentMark.objects.filter(student_course__in=regs))

    flagged = {}
    if features['prediction']:
        rows = (_approved_results(PredictionModel.COURSE).filter(prediction_request__student_course__in=regs)
                .select_related('prediction_request').order_by('created_at'))
        flagged = {row.prediction_request.student_course_id: row for row in rows}  # latest result per course wins
        estimate = (_approved_results(PredictionModel.SEMESTER)
                    .filter(prediction_request__student=student, prediction_request__academic_period=period,
                            prediction_request__student_course__isnull=True, predicted_gpa__isnull=False)
                    .select_related('prediction_request__model_version').order_by('-created_at').first())
        if estimate:
            v = estimate.prediction_request.model_version
            data['estimate'] = {
                'label': period.label, 'predicted_value': float(estimate.predicted_gpa),
                'prediction_time': estimate.created_at.date().isoformat(),
                'version_label': v.version_label, 'is_sample': v.is_sample,
                'explanation_summary': ', '.join(FEATURE_TEXT[i.feature_name] for i in estimate.indicators.all()[:3]),
            }

    by_course = defaultdict(list)
    for m in marks:
        by_course[m.student_course_id].append(m)
    for r in regs:
        assessed = [m for m in by_course[r.pk] if m.mark is not None]
        warning = flagged.get(r.pk)
        data['registrations'].append({
            'registration_id': str(r.pk), 'course_code': r.course_offering.course.course_code,
            'course_title': r.course_offering.course.title, 'credit_hours': float(r.course_offering.course.credit_hours),
            'assessed': float(sum(m.weight for m in assessed)),
            'score': float(sum(m.mark for m in assessed)) if assessed else None,
            'is_early_warning': bool(warning and warning.is_early_warning),
        })

    course_of = {r.pk: r.course_offering.course.title for r in regs}
    for m in marks:
        m.due_day = timezone.localtime(m.due_at).date() if m.due_at else None
        m.label = m.assessment_type.capitalize()
    upcoming = sorted((m for m in marks if m.due_day and m.due_day >= today and m.mark is None), key=lambda m: (m.due_day, m.label))
    per_day = Counter(m.due_day for m in upcoming)
    data['deadlines'] = [{'id': str(m.pk), 'date': m.due_day.isoformat(), 'title': m.label,
                          'course': course_of[m.student_course_id], 'clash': per_day[m.due_day] > 1}
                         for m in upcoming[:MAX_DEADLINES]]

    for r in regs:  # advisory wording: a flag suggests a review, it is not a verdict
        w = flagged.get(r.pk)
        if w and w.is_early_warning:
            data['alerts'].append({
                'id': f'warn-{r.pk}', 'kind': 'warning',
                'title': f'{r.course_offering.course.title} may need a review',
                'reason': 'An estimate suggests a review. It is an estimate, not a grade.',
                'action': 'See the estimate', 'to': '/student/predictions'})
    for day in [d for d, n in sorted(per_day.items()) if n > 1][:3]:
        same = [m for m in upcoming if m.due_day == day]
        data['alerts'].append({
            'id': f'clash-{day.isoformat()}', 'kind': 'conflict', 'title': f'{len(same)} deadlines on {day.day} {day:%B}',
            'reason': ', '.join(f'{m.label} ({course_of[m.student_course_id]})' for m in same) + ' are due the same day.',
            'action': 'Open workload', 'to': '/student/workload'})

    if features['study_plan']:
        plan = StudyPlan.objects.filter(student=student, academic_period=period).first()
        if plan:
            items = (StudyPlanItem.objects.filter(study_plan=plan).exclude(item_status='cancelled')
                     .select_related('student_course__course_offering__course').order_by('planned_start', 'task'))
            data['study_plan'] = [{
                'study_plan_item_id': str(i.study_plan_item_id), 'task': i.task,
                'course': i.student_course.course_offering.course.title if i.student_course else None,
                'duration_minutes': i.duration_minutes, 'item_status': i.item_status} for i in items]
    return data

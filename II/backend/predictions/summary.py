"""Stored estimates for one student, read only. Nothing here runs a model: a prediction appears only when an approved model
version has already produced a completed run. Estimates are returned in their own fields and are never official results."""
from students.dashboard import advanced_features
from .models import PredictionModel, PredictionResult, PredictionRun


def _results(student, task_type):
    return (PredictionResult.objects.filter(
        prediction_run__student=student, prediction_run__status=PredictionRun.COMPLETED,
        prediction_run__model_version__is_approved=True, prediction_run__model_version__prediction_model__task_type=task_type)
        .select_related('prediction_run__model_version', 'prediction_run__academic_period',
                        'prediction_run__student_course__course_offering__course').order_by('-prediction_run__executed_at'))


def _meta(r):
    run = r.prediction_run
    return {'version_label': run.model_version.version_label, 'generated_on': run.prediction_time.date().isoformat(),
            'period': run.academic_period.label, 'explanation_summary': r.explanation_summary or '',
            'confidence': float(r.confidence_or_probability) if r.confidence_or_probability is not None else None}


def build(student):
    if not advanced_features(student)['prediction']:
        return {'eligible': False}
    approved = PredictionModel.objects.filter(versions__is_approved=True).exists()
    semester, course, seen = [], [], set()
    for r in _results(student, PredictionModel.SEMESTER):
        if r.prediction_run.student_course_id is None and r.predicted_value is not None:
            semester.append({**_meta(r), 'predicted_value': float(r.predicted_value)})
    for r in _results(student, PredictionModel.COURSE):
        reg = r.prediction_run.student_course
        if reg is None or reg.pk in seen:
            continue  # the latest run for each registration wins
        seen.add(reg.pk)
        course.append({**_meta(r), 'course_code': reg.course_offering.course.course_code, 'course_title': reg.course_offering.course.title,
                       'is_early_warning': r.is_early_warning, 'category': r.predicted_category})
    return {'eligible': True, 'model_available': approved, 'semester_estimates': semester, 'course_estimates': course}

"""What the student sees on the Predictions page. Estimates are returned in their own fields, never as official results,
and every one carries its model version and date (FR-26, FR-27)."""
from academic.models import AcademicPeriod, StudentCourse
from students.dashboard import advanced_features
from . import features
from .models import PredictionModel, PredictionRequest, PredictionResult
from .service import approved_version

NOTICE = 'These are estimates, not grades. They are kept apart from the results you entered.'
NOT_USED = ('This estimate uses your university records only. Your study hours, class attendance, busiest week and external factors '
            'did not change it.')
OUT_OF_SCOPE = 'Predictions are available to Computer Science students only.'


def result_payload(r):
    req = r.prediction_request
    v = req.model_version
    return {
        'id': str(r.pk), 'task': v.prediction_model.task_type, 'version_label': v.version_label, 'is_sample': v.is_sample,
        'generated_on': r.created_at.date().isoformat(), 'period': req.academic_period.label,
        'course_code': req.student_course.course_offering.course.course_code if req.student_course_id else None,
        'course_title': req.student_course.course_offering.course.title if req.student_course_id else None,
        'feature_set': v.feature_set,
        'not_used_note': NOT_USED if v.feature_set == 'records_only' else None,
        'risk_class': r.risk_class, 'risk_probability': float(r.risk_probability) if r.risk_probability is not None else None,
        'predicted_gpa': float(r.predicted_gpa) if r.predicted_gpa is not None else None, 'is_early_warning': r.is_early_warning,
        'indicators': [{'text': features.FEATURE_TEXT[i.feature_name], 'direction': i.direction, 'contribution': float(i.contribution),
                        'is_external': i.is_external} for i in r.indicators.all()],
    }


def _latest(student, **filters):
    return (PredictionResult.objects.filter(prediction_request__student=student, prediction_request__request_status='completed',
                                            prediction_request__model_version__is_approved=True, **filters)
            .select_related('prediction_request__model_version__prediction_model', 'prediction_request__academic_period',
                            'prediction_request__student_course__course_offering__course')
            .prefetch_related('indicators').order_by('-created_at'))


def build(student):
    if not advanced_features(student)['prediction']:
        return {'eligible': False, 'detail': OUT_OF_SCOPE}
    period = AcademicPeriod.objects.filter(status=AcademicPeriod.OPEN).order_by('-start_date').first()
    course_model, semester_model = approved_version(PredictionModel.COURSE), approved_version(PredictionModel.SEMESTER)
    courses = list(StudentCourse.objects.filter(student=student, course_offering__academic_period=period)
                   .exclude(course_status=StudentCourse.DROPPED).select_related('course_offering__course')) if period else []
    latest_by_course = {}
    for r in _latest(student, prediction_request__student_course__isnull=False, prediction_request__academic_period=period):
        latest_by_course.setdefault(r.prediction_request.student_course_id, r)
    semester = _latest(student, prediction_request__student_course__isnull=True, prediction_request__academic_period=period).first()
    history = [result_payload(r) for r in _latest(student)[:30]]
    recent = PredictionRequest.objects.filter(student=student, request_status__in=('rejected', 'failed')).order_by('-requested_at')[:5]
    return {
        'eligible': True, 'notice': NOTICE, 'period': period.label if period else None,
        'model_available': {'course': course_model is not None, 'semester': semester_model is not None},
        'courses': [{'student_course_id': str(c.pk), 'course_code': c.course_offering.course.course_code, 'course_title': c.course_offering.course.title,
                     'attempt_number': c.attempt_number,
                     'latest': result_payload(latest_by_course[c.pk]) if c.pk in latest_by_course else None} for c in courses],
        'semester': result_payload(semester) if semester else None, 'history': history,
        'unsuccessful': [{'status': q.request_status, 'requested_on': q.requested_at.date().isoformat()} for q in recent],
    }

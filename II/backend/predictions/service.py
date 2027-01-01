"""Runs one prediction request through the lifecycle of Figure 4.3 and stores the outcome (FR-17 to FR-28)."""
from decimal import Decimal, InvalidOperation

from django.db import transaction
from django.utils import timezone

from academic.models import AcademicPeriod
from accounts.models import AuditLog
from accounts.notifications import notify
from . import client, features
from .models import ModelVersion, PredictionModel, PredictionRequest, PredictionResult, RiskIndicator

NO_MODEL = 'There is no approved prediction model yet, so no estimate can be made.'
DOWN = 'The prediction service is not available right now, so no estimate could be made. The rest of the system works as usual. Please try again later.'
BAD = 'The prediction service gave an answer that could not be used, so it was not stored. No estimate was made.'


class Outcome:
    def __init__(self, status, request=None, detail=None):
        self.status, self.request, self.detail = status, request, detail  # status: completed, rejected or failed


def approved_version(task_type):
    return (ModelVersion.objects.filter(prediction_model__task_type=task_type, is_approved=True).select_related('prediction_model')
            .order_by('-trained_at').first())


def _d(value, places, low, high):
    try:
        d = Decimal(str(value)).quantize(Decimal(1).scaleb(-places))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError('number')
    if not low <= d <= high:
        raise ValueError('range')
    return d


def _check(body, task, version):
    """Validates everything the service returned before any of it is stored."""
    if body.get('version_label') != version.version_label:
        raise ValueError('version')  # only the approved version may answer (FR-32)
    prob = _d(body['risk_probability'], 3, Decimal(0), Decimal(1)) if body.get('risk_probability') is not None else None
    gpa = _d(body['predicted_gpa'], 2, Decimal(0), Decimal(4)) if body.get('predicted_gpa') is not None else None
    if (task == PredictionModel.COURSE and prob is None) or (task == PredictionModel.SEMESTER and gpa is None):
        raise ValueError('missing value')
    out = []
    for i in body.get('indicators') or []:
        name = i.get('feature_name')
        if name not in features.FEATURE_TEXT or i.get('direction') not in ('raises', 'lowers'):
            raise ValueError('indicator')
        external = name in features.EXTERNAL
        if external and not version.uses_external_factors:
            raise ValueError('external')
        out.append((name, i['direction'], _d(i['contribution'], 4, Decimal(-99), Decimal(99)), external))
    return prob, gpa, out[:10]


def submit(student, kind, student_course=None, confirmed_attempt=None):
    period = AcademicPeriod.objects.filter(status=AcademicPeriod.OPEN).order_by('-start_date').first()
    if period is None:
        return Outcome('rejected', detail='There is no open academic period.')
    task = features.task_of(kind)
    req = PredictionRequest.objects.create(student=student, academic_period=period, student_course=student_course,
                                           request_status=PredictionRequest.REQUESTED, requested_at=timezone.now())

    def finish(status, detail, **extra):
        PredictionRequest.objects.filter(pk=req.pk).update(request_status=status, **extra)
        req.refresh_from_db()
        return Outcome('completed' if status == PredictionRequest.COMPLETED else status, req, detail)

    PredictionRequest.objects.filter(pk=req.pk).update(request_status=PredictionRequest.VALIDATING)
    if kind == 'course' and confirmed_attempt != student_course.attempt_number:  # FR-20: the student confirms the counted attempt
        return finish(PredictionRequest.REJECTED, 'Confirm the attempt number of this course before asking for an estimate.')
    version = approved_version(task)
    if version is None:
        return finish(PredictionRequest.REJECTED, NO_MODEL)
    try:
        if kind == 'course':
            inputs, _ = features.course_features(student, student_course, version)
        else:
            inputs, _ = features.semester_features(student, period, version)
    except features.Rejected as e:
        return finish(PredictionRequest.REJECTED, str(e), model_version=version)

    PredictionRequest.objects.filter(pk=req.pk).update(request_status=PredictionRequest.RUNNING, model_version=version, input_snapshot=inputs)
    try:
        body = client.predict(task, inputs)
        prob, gpa, indicators = _check(body, task, version)
    except client.NoApprovedModel:
        return finish(PredictionRequest.FAILED, NO_MODEL)
    except client.ServiceUnavailable:
        return finish(PredictionRequest.FAILED, DOWN)
    except (ValueError, KeyError, TypeError, AttributeError):
        return finish(PredictionRequest.FAILED, BAD)

    threshold = version.risk_threshold
    risk_class = None
    if task == PredictionModel.COURSE and threshold is not None:
        risk_class = 'at_risk' if prob >= threshold else 'not_at_risk'
    warning = risk_class == 'at_risk'  # FR-25: only when the approved threshold is reached
    with transaction.atomic():
        result = PredictionResult.objects.create(prediction_request=req, risk_class=risk_class, risk_probability=prob, predicted_gpa=gpa,
                                                 is_early_warning=warning, created_at=timezone.now())
        RiskIndicator.objects.bulk_create([RiskIndicator(prediction_result=result, feature_name=n, direction=d, contribution=c, is_external=e)
                                           for n, d, c, e in indicators])
        AuditLog.record('prediction_completed', actor=student.user, resource_type='PredictionRequest', resource_id=req.pk)
        if warning:  # no factor or number goes into the message
            notify(student, f'Estimate for {student_course.course_offering.course.course_code} needs a look. It is an estimate, not a grade. '
                            'Open Predictions or Advice for the reasons.', 'warning')
    detail = None if threshold is not None or task == PredictionModel.SEMESTER else \
        'No risk threshold has been approved yet, so the course is not classified and no warning is raised.'
    return finish(PredictionRequest.COMPLETED, detail)

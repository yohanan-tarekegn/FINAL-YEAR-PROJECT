"""Table 4.10. Predictions are estimates. They live only in these tables and are never written into the student's own results."""
import uuid

from django.db import models

from academic.models import AcademicPeriod, Student, StudentCourse


class PredictionModel(models.Model):
    COURSE, SEMESTER = 'course_level', 'semester_level'
    prediction_model_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task_type = models.CharField(max_length=20, unique=True)
    learning_type = models.CharField(max_length=20)  # classification or regression
    target_definition = models.TextField()


class ModelVersion(models.Model):
    """Only approved versions are used (FR-32). A version whose label starts with 'sample-' is fictional development data."""

    model_version_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    prediction_model = models.ForeignKey(PredictionModel, on_delete=models.PROTECT, related_name='versions')
    version_label = models.CharField(max_length=30)
    algorithm = models.CharField(max_length=50)
    # Records-only uses inputs 1 to 6 of Table 4.4; full uses all ten. The approved version says which one is active.
    RECORDS_ONLY, FULL = 'records_only', 'full'
    feature_set = models.CharField(max_length=15, default=RECORDS_ONLY)

    @property
    def uses_external_factors(self):
        return self.feature_set == self.FULL
    risk_threshold = models.DecimalField(max_digits=4, decimal_places=3, null=True, blank=True)
    evaluation_summary = models.JSONField(default=dict)
    is_approved = models.BooleanField(default=False)
    trained_at = models.DateTimeField()

    @property
    def is_sample(self):
        return self.version_label.startswith('sample-')


class PredictionRequest(models.Model):
    """Lifecycle: Figure 4.3. request_status: requested, validating, rejected, running, completed, failed."""

    REQUESTED, VALIDATING, REJECTED, RUNNING, COMPLETED, FAILED = 'requested', 'validating', 'rejected', 'running', 'completed', 'failed'
    prediction_request_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(Student, on_delete=models.PROTECT, related_name='prediction_requests')
    model_version = models.ForeignKey(ModelVersion, null=True, blank=True, on_delete=models.PROTECT, related_name='requests')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='prediction_requests')
    student_course = models.ForeignKey(StudentCourse, null=True, blank=True, on_delete=models.PROTECT, related_name='prediction_requests')
    input_snapshot = models.JSONField(default=dict)
    request_status = models.CharField(max_length=20)
    requested_at = models.DateTimeField()


class PredictionResult(models.Model):
    prediction_result_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    prediction_request = models.OneToOneField(PredictionRequest, on_delete=models.CASCADE, related_name='result')
    risk_class = models.CharField(max_length=15, null=True, blank=True)  # at_risk or not_at_risk (course level)
    risk_probability = models.DecimalField(max_digits=4, decimal_places=3, null=True, blank=True)
    predicted_gpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)  # semester level
    is_early_warning = models.BooleanField(default=False)
    created_at = models.DateTimeField()

    class Meta:
        constraints = [models.CheckConstraint(
            condition=models.Q(risk_probability__isnull=True) | models.Q(risk_probability__gte=0, risk_probability__lte=1),
            name='prediction_probability_0_to_1')]


class RiskIndicator(models.Model):
    RAISES, LOWERS = 'raises', 'lowers'
    risk_indicator_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    prediction_result = models.ForeignKey(PredictionResult, on_delete=models.CASCADE, related_name='indicators')
    feature_name = models.CharField(max_length=60)
    direction = models.CharField(max_length=10)
    contribution = models.DecimalField(max_digits=6, decimal_places=4)
    is_external = models.BooleanField(default=False)

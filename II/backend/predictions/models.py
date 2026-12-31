"""Predictions are estimates. They live only in these tables and are never written into official result tables."""
import uuid

from django.db import models

from academic.models import AcademicPeriod, Student, StudentCourse


class PredictionModel(models.Model):
    SEMESTER, COURSE = 'semester_performance', 'course_risk'
    prediction_model_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task_type = models.CharField(max_length=40)
    target_definition = models.TextField()
    description = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=20)


class ModelVersion(models.Model):
    model_version_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    prediction_model = models.ForeignKey(PredictionModel, on_delete=models.PROTECT, related_name='versions')
    version_label = models.CharField(max_length=40)
    training_data_reference = models.TextField(null=True, blank=True)
    evaluation_summary = models.JSONField(null=True, blank=True)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)


class PredictionRun(models.Model):
    COMPLETED = 'completed'
    prediction_run_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    model_version = models.ForeignKey(ModelVersion, on_delete=models.PROTECT, related_name='runs')
    student = models.ForeignKey(Student, on_delete=models.PROTECT, related_name='prediction_runs')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='prediction_runs')
    student_course = models.ForeignKey(StudentCourse, null=True, blank=True, on_delete=models.PROTECT, related_name='prediction_runs')
    prediction_time = models.DateTimeField()
    executed_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20)


class PredictionResult(models.Model):
    prediction_result_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    prediction_run = models.ForeignKey(PredictionRun, on_delete=models.CASCADE, related_name='results')
    predicted_value = models.DecimalField(max_digits=10, decimal_places=4, null=True, blank=True)
    predicted_category = models.CharField(max_length=60, null=True, blank=True)
    confidence_or_probability = models.DecimalField(max_digits=6, decimal_places=5, null=True, blank=True)
    is_early_warning = models.BooleanField(default=False)
    explanation_summary = models.TextField(null=True, blank=True)

    class Meta:
        constraints = [models.CheckConstraint(
            condition=models.Q(confidence_or_probability__isnull=True) | models.Q(confidence_or_probability__gte=0, confidence_or_probability__lte=1),
            name='prediction_probability_0_to_1')]

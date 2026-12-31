"""Table 4.11: advice, workload and study planning."""
import uuid

from django.db import models

from academic.models import AcademicPeriod, Student, StudentCourse


class AdviceRecord(models.Model):
    """One piece of rule-based advice kept in the student's history (FR-37, FR-39). It is advice, never a grade."""

    COURSE_RISK, COURSE_CHOICE, REPEATED_COURSE, WORKLOAD = 'course_risk', 'course_choice', 'repeated_course', 'workload'
    TOPICS = (COURSE_RISK, COURSE_CHOICE, REPEATED_COURSE, WORKLOAD)

    advice_record_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='advice_records')
    student_course = models.ForeignKey(StudentCourse, null=True, blank=True, on_delete=models.SET_NULL, related_name='advice_records')
    prediction_result = models.ForeignKey('predictions.PredictionResult', null=True, blank=True, on_delete=models.SET_NULL,
                                          related_name='advice_records')
    topic = models.CharField(max_length=40)
    advice_text = models.TextField()
    rule_basis = models.TextField()
    uses_external_factor = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(topic__in=['course_risk', 'course_choice', 'repeated_course', 'workload']),
                                              name='advice_topic_valid')]
        ordering = ['-created_at']


class WorkloadRecord(models.Model):
    workload_record_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='workload_records')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='workload_records')
    total_credits = models.SmallIntegerField()
    findings = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)


class StudyPlan(models.Model):
    study_plan_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='study_plans')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='study_plans')
    title = models.CharField(max_length=120)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['student', 'academic_period'], name='one_study_plan_per_period')]


class StudyPlanItem(models.Model):
    """Lifecycle: Figure 4.4. item_status: not_started, in_progress, deferred, completed, cancelled."""

    study_plan_item_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    study_plan = models.ForeignKey(StudyPlan, on_delete=models.CASCADE, related_name='items')
    student_course = models.ForeignKey(StudentCourse, null=True, blank=True, on_delete=models.SET_NULL, related_name='study_items')
    task = models.CharField(max_length=200)
    planned_start = models.DateTimeField()
    duration_minutes = models.SmallIntegerField()
    item_status = models.CharField(max_length=20, default='not_started')

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(duration_minutes__gt=0), name='study_item_duration_positive')]


class StudyAvailability(models.Model):
    """A recurring weekly slot in which the student can study. day_of_week: 1 = Monday ... 7 = Sunday."""

    study_availability_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='study_availability')
    day_of_week = models.SmallIntegerField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(day_of_week__gte=1, day_of_week__lte=7), name='availability_day_valid'),
            models.CheckConstraint(condition=models.Q(end_time__gt=models.F('start_time')), name='availability_end_after_start'),
        ]

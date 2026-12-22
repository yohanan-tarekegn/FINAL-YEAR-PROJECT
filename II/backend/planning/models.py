import uuid

from django.db import models

from academic.models import AcademicPeriod, CourseOffering, Student


class StudyPlan(models.Model):
    ACTIVE = 'active'
    study_plan_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='study_plans')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='study_plans')
    title = models.CharField(max_length=140)
    status = models.CharField(max_length=25)
    created_at = models.DateTimeField(auto_now_add=True)


class StudyPlanItem(models.Model):
    """Lifecycle: Figure 4.4. Values: not_started, in_progress, deferred, completed, cancelled."""

    study_plan_item_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    study_plan = models.ForeignKey(StudyPlan, on_delete=models.CASCADE, related_name='items')
    title = models.CharField(max_length=160)
    description = models.TextField(null=True, blank=True)
    planned_start = models.DateField(null=True, blank=True)
    planned_end = models.DateField(null=True, blank=True)
    offering = models.ForeignKey(CourseOffering, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    due_date = models.DateField(null=True, blank=True)
    estimated_minutes = models.IntegerField(null=True, blank=True)
    completion_status = models.CharField(max_length=25, default='not_started')

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(estimated_minutes__gt=0), name='study_item_minutes_positive')]

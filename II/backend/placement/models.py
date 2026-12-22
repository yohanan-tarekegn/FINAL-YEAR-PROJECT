"""Selection guidance tables (Table 4.8). Advisory output (PlacementRecommendation) and official decisions
(PlacementDecision) are separate tables, and a decision is only ever entered by an authorized placement user."""
import uuid

from django.db import models
from django.db.models import Q


def _id():
    return models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


class PlacementCycle(models.Model):
    DRAFT, OPEN, CLOSED = 'draft', 'open', 'closed'
    placement_cycle_id = _id()
    cycle_name = models.CharField(max_length=120)
    academic_year = models.CharField(max_length=20)
    status = models.CharField(max_length=25)
    stage_one_start = models.DateField(null=True, blank=True)
    stage_one_end = models.DateField(null=True, blank=True)
    stage_two_start = models.DateField(null=True, blank=True)
    stage_two_end = models.DateField(null=True, blank=True)


class AcademicField(models.Model):
    field_id = _id()
    placement_cycle = models.ForeignKey(PlacementCycle, on_delete=models.PROTECT, related_name='fields')
    field_code = models.CharField(max_length=40)
    field_name = models.CharField(max_length=160)
    description = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_pre_engineering = models.BooleanField(default=False)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['placement_cycle', 'field_code'], name='unique_field_code_per_cycle')]


class EngineeringProgrammeOption(models.Model):
    engineering_option_id = _id()
    placement_cycle = models.ForeignKey(PlacementCycle, on_delete=models.PROTECT, related_name='engineering_options')
    programme_code = models.CharField(max_length=40)
    programme_name = models.CharField(max_length=160)
    description = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['placement_cycle', 'programme_code'], name='unique_option_code_per_cycle')]


class EligibilityPolicy(models.Model):
    ONE, TWO = 'stage_one', 'stage_two'
    eligibility_policy_id = _id()
    policy_name = models.CharField(max_length=140)
    stage = models.CharField(max_length=20)
    description = models.TextField(null=True, blank=True)
    approval_reference = models.CharField(max_length=120, null=True, blank=True)


class PolicyVersion(models.Model):
    VERIFIED, UNVERIFIED = 'verified', 'unverified'
    policy_version_id = _id()
    eligibility_policy = models.ForeignKey(EligibilityPolicy, on_delete=models.PROTECT, related_name='versions')
    placement_cycle = models.ForeignKey(PlacementCycle, on_delete=models.PROTECT, related_name='policy_versions')
    version_number = models.IntegerField()
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)
    verification_status = models.CharField(max_length=25, default=UNVERIFIED)
    policy_document_reference = models.TextField(null=True, blank=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=Q(version_number__gt=0), name='policy_version_positive'),
                       models.UniqueConstraint(fields=['eligibility_policy', 'placement_cycle', 'version_number'], name='unique_policy_version')]


class StudentFieldSelection(models.Model):
    field_selection_id = _id()
    student = models.ForeignKey('academic.Student', on_delete=models.PROTECT, related_name='field_selections')
    placement_cycle = models.ForeignKey(PlacementCycle, on_delete=models.PROTECT, related_name='selections')
    field = models.ForeignKey(AcademicField, on_delete=models.PROTECT, related_name='selections')
    recorded_by = models.ForeignKey('accounts.User', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    source_reference = models.CharField(max_length=120, null=True, blank=True)
    recorded_at = models.DateTimeField()

    class Meta:
        constraints = [models.UniqueConstraint(fields=['student', 'placement_cycle'], name='one_selection_per_cycle')]


class StudentPreference(models.Model):
    preference_id = _id()
    student = models.ForeignKey('academic.Student', on_delete=models.CASCADE, related_name='placement_preferences')
    placement_cycle = models.ForeignKey(PlacementCycle, on_delete=models.PROTECT, related_name='preferences')
    stage = models.CharField(max_length=20)
    field = models.ForeignKey(AcademicField, null=True, blank=True, on_delete=models.PROTECT, related_name='+')
    engineering_option = models.ForeignKey(EngineeringProgrammeOption, null=True, blank=True, on_delete=models.PROTECT, related_name='+')
    preference_rank = models.SmallIntegerField()
    interest_notes = models.TextField(null=True, blank=True)
    submitted_at = models.DateTimeField()

    class Meta:
        constraints = [models.CheckConstraint(condition=Q(preference_rank__gt=0), name='preference_rank_positive')]


class EligibilityEvaluation(models.Model):
    BLOCKED, COMPLETED = 'blocked', 'completed'
    evaluation_id = _id()
    student = models.ForeignKey('academic.Student', on_delete=models.PROTECT, related_name='eligibility_evaluations')
    placement_cycle = models.ForeignKey(PlacementCycle, on_delete=models.PROTECT, related_name='evaluations')
    policy_version = models.ForeignKey(PolicyVersion, null=True, blank=True, on_delete=models.PROTECT, related_name='evaluations')
    stage = models.CharField(max_length=20)
    evaluation_status = models.CharField(max_length=30)
    outcome = models.CharField(max_length=30, null=True, blank=True)
    criteria_snapshot = models.JSONField()
    evaluated_at = models.DateTimeField()


class PlacementRecommendation(models.Model):
    recommendation_id = _id()
    evaluation = models.ForeignKey(EligibilityEvaluation, on_delete=models.CASCADE, related_name='recommendations')
    field = models.ForeignKey(AcademicField, null=True, blank=True, on_delete=models.PROTECT, related_name='+')
    engineering_option = models.ForeignKey(EngineeringProgrammeOption, null=True, blank=True, on_delete=models.PROTECT, related_name='+')
    explanation = models.TextField()
    created_at = models.DateTimeField()


class PlacementDecision(models.Model):
    APPROVED, NOT_APPROVED, DEFERRED = 'approved', 'not_approved', 'deferred'
    decision_id = _id()
    evaluation = models.OneToOneField(EligibilityEvaluation, on_delete=models.PROTECT, related_name='decision')
    decided_by = models.ForeignKey('accounts.User', on_delete=models.PROTECT, related_name='+')
    field = models.ForeignKey(AcademicField, null=True, blank=True, on_delete=models.PROTECT, related_name='+')
    engineering_option = models.ForeignKey(EngineeringProgrammeOption, null=True, blank=True, on_delete=models.PROTECT, related_name='+')
    decision_status = models.CharField(max_length=30)
    decision_date = models.DateTimeField()
    official_reference = models.CharField(max_length=120, null=True, blank=True)

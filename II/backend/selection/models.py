"""Selection advice (Table 4.12, FR-40 to FR-47). Advice only: nothing here is a placement decision, and nothing here writes to
any other table."""
import uuid

from django.db import models

from academic.models import Student


def _id():
    return models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


class SelectionOption(models.Model):
    FIELD, DEPARTMENT = 1, 2  # stage 1: a field (first year); stage 2: a Pre-Engineering department
    selection_option_id = _id()
    stage = models.SmallIntegerField()
    name = models.CharField(max_length=150)
    description = models.TextField()
    required_stream = models.CharField(max_length=10, blank=True, default='')  # natural, social, or empty for both
    source_note = models.CharField(max_length=255)  # published source and date
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(stage__in=[1, 2]), name='option_stage_1_or_2'),
                       models.UniqueConstraint(fields=['stage', 'name'], name='unique_option_name_per_stage')]


class OptionCriterion(models.Model):
    SUBJECT, INTEREST, STRENGTH, MINIMUM = 'subject', 'interest', 'strength', 'minimum_result'
    TYPES = (SUBJECT, INTEREST, STRENGTH, MINIMUM)
    option_criterion_id = _id()
    selection_option = models.ForeignKey(SelectionOption, on_delete=models.CASCADE, related_name='criteria')
    criterion_type = models.CharField(max_length=20)
    criterion_value = models.CharField(max_length=80)
    minimum_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)  # percent; only where officially published
    weight = models.DecimalField(max_digits=4, decimal_places=3)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(weight__gt=0), name='criterion_weight_positive')]


class EntryPoint(models.Model):
    """Table 4.17: the lowest points accepted in a past year, provided by the registrar. Real values come from the registrar; none are invented."""

    entry_point_id = _id()
    selection_option = models.ForeignKey(SelectionOption, on_delete=models.CASCADE, related_name='entry_points')
    provided_by = models.ForeignKey('academic.Staff', on_delete=models.PROTECT, related_name='+')
    entry_year = models.SmallIntegerField()
    points = models.DecimalField(max_digits=6, decimal_places=2)
    maximum_points = models.DecimalField(max_digits=6, decimal_places=2)
    measurement = models.CharField(max_length=40)  # for example Grade 12 total or CGPA

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(maximum_points__gt=0, points__gte=0), name='entry_point_range'),
                       models.UniqueConstraint(fields=['selection_option', 'entry_year', 'measurement'], name='unique_entry_point_per_year')]


class SelectionRequest(models.Model):
    """Lifecycle of Figure 4.5."""

    DRAFT, SUBMITTED, NEEDS_INFORMATION, COMPARING, ADVICE_AVAILABLE, CANCELLED = (
        'draft', 'submitted', 'needs_information', 'comparing', 'advice_available', 'cancelled')
    selection_request_id = _id()
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='selection_requests')
    stage = models.SmallIntegerField()
    stream = models.CharField(max_length=10, blank=True, default='')  # natural or social; first-year requests only
    student_points = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)  # same scale as the entry points
    request_status = models.CharField(max_length=25, default=DRAFT)
    created_at = models.DateTimeField(auto_now_add=True)


class SelectionResultInput(models.Model):
    GRADE_12, FIRST_SEMESTER, SECOND_SEMESTER = 'grade_12', 'first_semester', 'second_semester'
    SOURCES = (GRADE_12, FIRST_SEMESTER, SECOND_SEMESTER)
    selection_result_input_id = _id()
    selection_request = models.ForeignKey(SelectionRequest, on_delete=models.CASCADE, related_name='results')
    result_source = models.CharField(max_length=20)
    subject = models.CharField(max_length=80)
    score = models.DecimalField(max_digits=5, decimal_places=2)
    maximum_score = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(maximum_score__gt=0, score__gte=0), name='result_input_range')]


class SelectionProfileItem(models.Model):
    INTEREST, STRENGTH, WEAKNESS = 'interest', 'strength', 'weakness'
    TYPES = (INTEREST, STRENGTH, WEAKNESS)
    selection_profile_item_id = _id()
    selection_request = models.ForeignKey(SelectionRequest, on_delete=models.CASCADE, related_name='profile_items')
    item_type = models.CharField(max_length=15)
    topic = models.CharField(max_length=80)


class SelectionAdvice(models.Model):
    selection_advice_id = _id()
    selection_request = models.ForeignKey(SelectionRequest, on_delete=models.CASCADE, related_name='advice')
    selection_option = models.ForeignKey(SelectionOption, on_delete=models.PROTECT, related_name='advice')
    rank_order = models.SmallIntegerField()
    match_score = models.DecimalField(max_digits=4, decimal_places=3)
    entry_estimate_low = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    entry_estimate_high = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    entry_result = models.CharField(max_length=15, default='not_estimated')  # above, within, below or not_estimated
    rule_version = models.CharField(max_length=30, blank=True, default='')
    reasons = models.TextField()  # JSON text: {"for": [...], "against": [...], "coverage": 0.7}

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(match_score__gte=0, match_score__lte=1), name='match_score_0_to_1'),
                       models.UniqueConstraint(fields=['selection_request', 'rank_order'], name='unique_rank_per_request')]

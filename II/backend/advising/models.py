"""Advising tables of the data dictionary (Table 4.7)."""
import uuid

from django.db import models
from django.db.models import F, Q


def _id():
    return models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


class AdvisorAssignment(models.Model):
    advisor_assignment_id = _id()
    student = models.ForeignKey('academic.Student', on_delete=models.PROTECT, related_name='advisor_assignments')
    advisor_staff = models.ForeignKey('academic.Staff', on_delete=models.PROTECT, related_name='advisee_assignments')
    assigned_from = models.DateField()
    assigned_to = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [models.CheckConstraint(
            condition=Q(assigned_to__isnull=True) | Q(assigned_to__gte=F('assigned_from')), name='assignment_dates_ordered')]


class AdvisingSession(models.Model):
    advising_session_id = _id()
    student = models.ForeignKey('academic.Student', on_delete=models.PROTECT, related_name='advising_sessions')
    advisor_staff = models.ForeignKey('academic.Staff', on_delete=models.PROTECT, related_name='advising_sessions')
    session_datetime = models.DateTimeField()
    summary = models.TextField(null=True, blank=True)


class AdvisingRecommendation(models.Model):
    advising_recommendation_id = _id()
    advising_session = models.ForeignKey(AdvisingSession, null=True, blank=True, on_delete=models.PROTECT, related_name='recommendations')
    student = models.ForeignKey('academic.Student', on_delete=models.PROTECT, related_name='advising_recommendations')
    recommendation_text = models.TextField()
    recommendation_type = models.CharField(max_length=40)
    created_at = models.DateTimeField()

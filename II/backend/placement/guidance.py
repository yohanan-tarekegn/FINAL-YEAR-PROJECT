"""Selection guidance (SUC-010, FR-92 to FR-97, FR-100).

The data dictionary stores the approved eligibility criteria as policy text, not as rules a program can apply, so this module
does not decide who is eligible. It (1) refuses to evaluate unless the policy is verified and current, the cycle and stage are
open and the student's required inputs exist (FR-100), and (2) when they do, records an advisory comparison of the student's
ranked choices together with the policy version and the student's official results, and marks the outcome "needs review" for
authorized placement personnel, who alone record the official decision (FR-98).
"""
from datetime import date

from django.db import transaction
from django.utils import timezone

from academic.models import SemesterSummary
from .models import (EligibilityEvaluation, EligibilityPolicy, PlacementCycle, PlacementRecommendation, PolicyVersion,
                     StudentFieldSelection, StudentPreference)

STAGES = (EligibilityPolicy.ONE, EligibilityPolicy.TWO)


def open_cycle():
    return PlacementCycle.objects.filter(status=PlacementCycle.OPEN).order_by('-academic_year').first()


def selected_pre_engineering(student, cycle):
    return StudentFieldSelection.objects.filter(student=student, placement_cycle=cycle, field__is_pre_engineering=True).exists()


def policy_state(cycle, stage, today=None):
    """Returns (version or None, reason or None)."""
    today = today or date.today()
    versions = list(PolicyVersion.objects.filter(placement_cycle=cycle, eligibility_policy__stage=stage)
                    .select_related('eligibility_policy').order_by('-version_number'))
    if not versions:
        return None, 'No policy has been entered for this stage and cycle.'
    verified = [v for v in versions if v.verification_status == PolicyVersion.VERIFIED]
    if not verified:
        return None, 'The policy for this stage has not been verified yet.'
    current = [v for v in verified if v.effective_from <= today and (v.effective_to is None or v.effective_to >= today)]
    if not current:
        return None, 'The verified policy for this stage is not in effect today.'
    return current[0], None


def window_reason(cycle, stage, today=None):
    today = today or date.today()
    start, end = ((cycle.stage_one_start, cycle.stage_one_end) if stage == EligibilityPolicy.ONE
                  else (cycle.stage_two_start, cycle.stage_two_end))
    if start and today < start or end and today > end:
        return 'This stage is not open today according to the cycle dates.'
    return None


def preferences_of(student, cycle, stage):
    return list(StudentPreference.objects.filter(student=student, placement_cycle=cycle, stage=stage)
                .select_related('field', 'engineering_option').order_by('preference_rank'))


def _name(p):
    return (p.field.field_name, p.field.description) if p.field_id else (p.engineering_option.programme_name, p.engineering_option.description)


def evaluate(student, cycle, stage):
    now = timezone.now()
    reasons = []
    version, reason = policy_state(cycle, stage)
    if reason:
        reasons.append(reason)
    if (w := window_reason(cycle, stage)):
        reasons.append(w)
    prefs = preferences_of(student, cycle, stage)
    if not prefs:
        reasons.append('Enter and save at least one preference first.')
    catalogue = cycle.fields.filter(is_active=True).exists() if stage == EligibilityPolicy.ONE else cycle.engineering_options.filter(is_active=True).exists()
    if not catalogue:
        reasons.append('No approved fields or programmes are listed for this stage.')

    with transaction.atomic():
        if reasons:
            return EligibilityEvaluation.objects.create(
                student=student, placement_cycle=cycle, policy_version=version, stage=stage, evaluation_status=EligibilityEvaluation.BLOCKED,
                outcome=None, criteria_snapshot={'reasons': reasons}, evaluated_at=now)
        last = SemesterSummary.objects.filter(student=student).select_related('academic_period').order_by('-academic_period__start_date').first()
        snapshot = {
            'policy': {'name': version.eligibility_policy.policy_name, 'version_number': version.version_number,
                       'approval_reference': version.eligibility_policy.approval_reference,
                       'document_reference': version.policy_document_reference, 'criteria_text': version.eligibility_policy.description},
            'official_results': {'period': last.academic_period.label if last else None,
                                 'cumulative_gpa': float(last.cumulative_gpa) if last and last.cumulative_gpa is not None else None},
            'preferences': [{'rank': p.preference_rank, 'name': _name(p)[0], 'interest_notes': p.interest_notes or ''} for p in prefs]}
        ev = EligibilityEvaluation.objects.create(
            student=student, placement_cycle=cycle, policy_version=version, stage=stage, evaluation_status=EligibilityEvaluation.COMPLETED,
            outcome='needs_review', criteria_snapshot=snapshot, evaluated_at=now)
        for p in prefs:
            name, requirements = _name(p)
            PlacementRecommendation.objects.create(
                evaluation=ev, field_id=p.field_id, engineering_option_id=p.engineering_option_id, created_at=now,
                explanation=(f'Your choice {p.preference_rank}: {name}. Approved requirements: {requirements or "not described in the catalogue"}. '
                             f'Compared using policy "{version.eligibility_policy.policy_name}", version {version.version_number}. '
                             'This is advice only. The policy text is checked by authorized placement personnel, who record the official decision.'))
        return ev

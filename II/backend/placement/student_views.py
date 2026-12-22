"""The student's own selection guidance. An evaluation and its advice are shown apart from any official decision."""
from django.db import transaction
from django.utils import timezone
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student
from accounts.models import AuditLog, Role
from accounts.permissions import role_required
from . import guidance
from .models import (AcademicField, EligibilityEvaluation, EligibilityPolicy, EngineeringProgrammeOption, PlacementDecision,
                     StudentPreference)


def _catalogue(cycle, stage):
    if stage == EligibilityPolicy.ONE:
        return [{'id': str(f.pk), 'name': f.field_name, 'code': f.field_code, 'description': f.description or ''}
                for f in cycle.fields.filter(is_active=True).order_by('field_name')]
    return [{'id': str(o.pk), 'name': o.programme_name, 'code': o.programme_code, 'description': o.description or ''}
            for o in cycle.engineering_options.filter(is_active=True).order_by('programme_name')]


def _evaluation_payload(ev):
    out = {'evaluation_id': str(ev.pk), 'status': ev.evaluation_status, 'outcome': ev.outcome, 'evaluated_at': ev.evaluated_at,
           'policy_version': None, 'reasons': [], 'comparison': [], 'basis': None}
    if ev.evaluation_status == EligibilityEvaluation.BLOCKED:
        out['reasons'] = ev.criteria_snapshot.get('reasons', [])
        return out
    snap = ev.criteria_snapshot
    out['policy_version'] = {'name': snap['policy']['name'], 'version_number': snap['policy']['version_number'],
                             'reference': snap['policy']['document_reference'] or snap['policy']['approval_reference']}
    out['basis'] = {'criteria_text': snap['policy']['criteria_text'], 'official_results': snap['official_results']}
    out['comparison'] = [{'name': r.field.field_name if r.field_id else r.engineering_option.programme_name, 'explanation': r.explanation}
                         for r in ev.recommendations.select_related('field', 'engineering_option').order_by('created_at', 'pk')]
    return out


class SelectionBase(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def student(self, request):
        return Student.objects.filter(user=request.user).first()


class SelectionView(SelectionBase):
    def get(self, request):
        student = self.student(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        cycle = guidance.open_cycle()
        if cycle is None:
            return Response({'cycle': None})
        stages = {}
        pre_eng = guidance.selected_pre_engineering(student, cycle)
        for stage in guidance.STAGES:
            available = stage == EligibilityPolicy.ONE or pre_eng
            version, reason = guidance.policy_state(cycle, stage) if available else (None, None)
            entry = {'available': available, 'policy_ready': version is not None, 'policy_reason': reason, 'catalogue': [], 'preferences': [],
                     'evaluation': None, 'decision': None,
                     'unavailable_reason': None if available else 'Stage Two is only for students recorded as having selected Pre-Engineering.'}
            if available:
                entry['catalogue'] = _catalogue(cycle, stage)
                entry['preferences'] = [{'id': str(p.field_id or p.engineering_option_id), 'name': guidance._name(p)[0], 'interest_notes': p.interest_notes or ''}
                                        for p in guidance.preferences_of(student, cycle, stage)]
                ev = EligibilityEvaluation.objects.filter(student=student, placement_cycle=cycle, stage=stage).order_by('-evaluated_at').first()
                if ev:
                    entry['evaluation'] = _evaluation_payload(ev)
                    d = PlacementDecision.objects.filter(evaluation__student=student, evaluation__placement_cycle=cycle, evaluation__stage=stage).select_related('field', 'engineering_option').order_by('-decision_date').first()
                    if d:  # official, shown separately from the advice above
                        entry['decision'] = {'status': d.decision_status, 'decided_on': d.decision_date, 'reference': d.official_reference,
                                             'name': d.field.field_name if d.field_id else d.engineering_option.programme_name if d.engineering_option_id else None}
            stages[stage] = entry
        return Response({'cycle': {'id': str(cycle.pk), 'name': cycle.cycle_name, 'academic_year': cycle.academic_year}, 'stages': stages})


class PreferencesView(SelectionBase):
    def put(self, request):
        """Replaces the student's ranked preferences for one stage. The order of the list is the rank."""
        student = self.student(request)
        cycle = guidance.open_cycle()
        stage = request.data.get('stage')
        raw = request.data.get('preferences')
        if student is None or cycle is None or stage not in guidance.STAGES:
            return Response({'detail': 'Selection guidance is not open for you right now.'}, status=400)
        if stage == EligibilityPolicy.TWO and not guidance.selected_pre_engineering(student, cycle):
            return Response({'detail': 'Stage Two is only for students recorded as having selected Pre-Engineering.'}, status=403)
        if not isinstance(raw, list) or not 1 <= len(raw) <= 20:
            return Response({'detail': 'Choose between 1 and 20 options.'}, status=400)
        ids, rows = set(), []
        for item in raw:
            oid = str(item.get('id')) if isinstance(item, dict) else None
            notes = str(item.get('interest_notes') or '').strip() if isinstance(item, dict) else ''
            if oid in ids or len(notes) > 1000:
                return Response({'detail': 'Each option can be chosen once, and notes can have at most 1000 characters.'}, status=400)
            try:
                if stage == EligibilityPolicy.ONE:
                    target = AcademicField.objects.filter(pk=oid, placement_cycle=cycle, is_active=True).first()
                else:
                    target = EngineeringProgrammeOption.objects.filter(pk=oid, placement_cycle=cycle, is_active=True).first()
            except Exception:
                target = None
            if target is None:
                return Response({'detail': 'Choose only options from the current list.'}, status=400)
            ids.add(oid)
            rows.append((target, notes))
        now = timezone.now()
        with transaction.atomic():
            StudentPreference.objects.filter(student=student, placement_cycle=cycle, stage=stage).delete()
            for rank, (target, notes) in enumerate(rows, start=1):
                kw = {'field': target} if stage == EligibilityPolicy.ONE else {'engineering_option': target}
                StudentPreference.objects.create(student=student, placement_cycle=cycle, stage=stage, preference_rank=rank,
                                                 interest_notes=notes or None, submitted_at=now, **kw)
        AuditLog.record('placement_preferences_saved', actor=request.user, resource_type='StudentPreference', stage=stage, count=len(rows))
        return Response({'saved': len(rows)})


class EvaluateView(SelectionBase):
    def post(self, request):
        student, cycle, stage = self.student(request), guidance.open_cycle(), request.data.get('stage')
        if student is None or cycle is None or stage not in guidance.STAGES:
            return Response({'detail': 'Selection guidance is not open for you right now.'}, status=400)
        if stage == EligibilityPolicy.TWO and not guidance.selected_pre_engineering(student, cycle):
            return Response({'detail': 'Stage Two is only for students recorded as having selected Pre-Engineering.'}, status=403)
        ev = guidance.evaluate(student, cycle, stage)
        AuditLog.record('placement_evaluation_run', actor=request.user, resource_type='EligibilityEvaluation', resource_id=ev.pk,
                        stage=stage, status=ev.evaluation_status)
        return Response(_evaluation_payload(ev))

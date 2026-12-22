"""Placement personnel maintenance of cycles, catalogue, policies, selections and official decisions (FR-91, FR-98, FR-99).
Only the placement role may use these; the administrator has no route to change a placement decision (Table 4.1)."""
from django.db.models.deletion import ProtectedError
from django.utils import timezone
from rest_framework import serializers, viewsets
from rest_framework.response import Response
from rest_framework.routers import SimpleRouter
from rest_framework.views import APIView

from academic.admin_serializers import Checked
from academic.models import Student
from accounts.models import AuditLog, Role
from accounts.notifications import notify
from accounts.permissions import role_required
from . import models as m


class CycleSerializer(Checked):
    status = serializers.ChoiceField(['draft', 'open', 'closed'])

    class Meta:
        model = m.PlacementCycle
        fields = ['placement_cycle_id', 'cycle_name', 'academic_year', 'status', 'stage_one_start', 'stage_one_end', 'stage_two_start', 'stage_two_end']
        read_only_fields = ['placement_cycle_id']

    def validate(self, attrs):
        for a, b in (('stage_one_start', 'stage_one_end'), ('stage_two_start', 'stage_two_end')):
            if self.current(attrs, a) and self.current(attrs, b) and self.current(attrs, b) < self.current(attrs, a):
                raise serializers.ValidationError('An end date cannot be before its start date.')
        if self.current(attrs, 'status') == 'open':
            self.require_unique(m.PlacementCycle, 'Another cycle is already open. Close it first.', status='open')
        if self.instance is not None and self.instance.status == 'closed' and self.current(attrs, 'status') != 'closed':
            raise serializers.ValidationError('A closed cycle cannot be reopened.')
        self.require_unique(m.PlacementCycle, 'That cycle name already exists for this academic year.',
                            cycle_name__iexact=self.current(attrs, 'cycle_name'), academic_year=self.current(attrs, 'academic_year'))
        return attrs


class CatalogueSerializer(Checked):
    """Shared checks for fields and engineering options: the cycle is fixed once created."""

    def validate(self, attrs):
        if self.changed(attrs, 'placement_cycle'):
            raise serializers.ValidationError('The cycle cannot change. Add the entry to the other cycle instead.')
        if self.current(attrs, 'placement_cycle').status == 'closed':
            raise serializers.ValidationError('A closed cycle cannot be changed.')
        return attrs


class FieldSerializer(CatalogueSerializer):
    cycle_name = serializers.CharField(source='placement_cycle.cycle_name', read_only=True)

    class Meta:
        model = m.AcademicField
        fields = ['field_id', 'placement_cycle', 'cycle_name', 'field_code', 'field_name', 'description', 'is_active', 'is_pre_engineering']
        read_only_fields = ['field_id']
        validators = []

    def validate(self, attrs):
        attrs = super().validate(attrs)
        self.require_unique(m.AcademicField, 'That field code is already used in this cycle.',
                            placement_cycle=self.current(attrs, 'placement_cycle'), field_code=self.current(attrs, 'field_code'))
        return attrs


class OptionSerializer(CatalogueSerializer):
    cycle_name = serializers.CharField(source='placement_cycle.cycle_name', read_only=True)

    class Meta:
        model = m.EngineeringProgrammeOption
        fields = ['engineering_option_id', 'placement_cycle', 'cycle_name', 'programme_code', 'programme_name', 'description', 'is_active']
        read_only_fields = ['engineering_option_id']
        validators = []

    def validate(self, attrs):
        attrs = super().validate(attrs)
        self.require_unique(m.EngineeringProgrammeOption, 'That programme code is already used in this cycle.',
                            placement_cycle=self.current(attrs, 'placement_cycle'), programme_code=self.current(attrs, 'programme_code'))
        return attrs


class PolicySerializer(Checked):
    stage = serializers.ChoiceField(['stage_one', 'stage_two'])

    class Meta:
        model = m.EligibilityPolicy
        fields = ['eligibility_policy_id', 'policy_name', 'stage', 'description', 'approval_reference']
        read_only_fields = ['eligibility_policy_id']

    def validate(self, attrs):
        if self.changed(attrs, 'stage') and self.instance.versions.exists():
            raise serializers.ValidationError('The stage cannot change once the policy has versions.')
        return attrs


class VersionSerializer(Checked):
    verification_status = serializers.ChoiceField(['verified', 'unverified'], default='unverified')
    policy_name = serializers.CharField(source='eligibility_policy.policy_name', read_only=True)
    stage = serializers.CharField(source='eligibility_policy.stage', read_only=True)
    cycle_name = serializers.CharField(source='placement_cycle.cycle_name', read_only=True)

    class Meta:
        model = m.PolicyVersion
        fields = ['policy_version_id', 'eligibility_policy', 'policy_name', 'stage', 'placement_cycle', 'cycle_name', 'version_number',
                  'effective_from', 'effective_to', 'verification_status', 'policy_document_reference']
        read_only_fields = ['policy_version_id']
        validators = []

    def validate(self, attrs):
        if self.current(attrs, 'effective_to') and self.current(attrs, 'effective_to') < self.current(attrs, 'effective_from'):
            raise serializers.ValidationError('The end date cannot be before the start date.')
        if self.instance is not None and self.instance.evaluations.exists():
            for f in ('eligibility_policy', 'placement_cycle', 'version_number', 'effective_from', 'policy_document_reference'):
                if self.changed(attrs, f):
                    raise serializers.ValidationError('This version was used in evaluations. Only its end date and verification can change; add a new version for other changes.')
        if self.current(attrs, 'verification_status') == 'verified' and not (self.current(attrs, 'policy_document_reference') or '').strip():
            raise serializers.ValidationError('Enter the controlled source reference before marking a version as verified.')
        self.require_unique(m.PolicyVersion, 'That version number already exists for this policy and cycle.',
                            eligibility_policy=self.current(attrs, 'eligibility_policy'), placement_cycle=self.current(attrs, 'placement_cycle'),
                            version_number=self.current(attrs, 'version_number'))
        return attrs


class SelectionSerializer(Checked):
    student_number = serializers.CharField(source='student.student_number', read_only=True)
    student_name = serializers.CharField(source='student.user.full_name', read_only=True)
    field_name = serializers.CharField(source='field.field_name', read_only=True)
    cycle_name = serializers.CharField(source='placement_cycle.cycle_name', read_only=True)

    class Meta:
        model = m.StudentFieldSelection
        fields = ['field_selection_id', 'student', 'student_number', 'student_name', 'placement_cycle', 'cycle_name', 'field', 'field_name', 'source_reference']
        read_only_fields = ['field_selection_id']
        validators = []

    def validate(self, attrs):
        if self.instance is not None and (self.changed(attrs, 'student') or self.changed(attrs, 'placement_cycle')):
            raise serializers.ValidationError('The student and cycle cannot change.')
        if self.current(attrs, 'field').placement_cycle_id != self.current(attrs, 'placement_cycle').pk:
            raise serializers.ValidationError('That field is not offered in this cycle.')
        self.require_unique(m.StudentFieldSelection, 'A selection is already recorded for this student in this cycle.',
                            student=self.current(attrs, 'student'), placement_cycle=self.current(attrs, 'placement_cycle'))
        return attrs


class DecisionSerializer(Checked):
    decision_status = serializers.ChoiceField(['approved', 'not_approved', 'deferred'])
    student_number = serializers.CharField(source='evaluation.student.student_number', read_only=True)
    student_name = serializers.CharField(source='evaluation.student.user.full_name', read_only=True)
    stage = serializers.CharField(source='evaluation.stage', read_only=True)

    class Meta:
        model = m.PlacementDecision
        fields = ['decision_id', 'evaluation', 'student_number', 'student_name', 'stage', 'field', 'engineering_option', 'decision_status',
                  'decision_date', 'official_reference']
        read_only_fields = ['decision_id', 'decision_date']
        validators = []

    def validate(self, attrs):
        ev = self.current(attrs, 'evaluation')
        if self.instance is not None:
            if self.changed(attrs, 'evaluation'):
                raise serializers.ValidationError('The evaluation of a decision cannot change.')
            if self.instance.decision_status != 'deferred':
                raise serializers.ValidationError('An official decision is final. Only a deferred decision can be updated.')
        elif m.PlacementDecision.objects.filter(evaluation=ev).exists():
            raise serializers.ValidationError('A decision is already recorded for this evaluation.')
        if ev.evaluation_status != m.EligibilityEvaluation.COMPLETED:
            raise serializers.ValidationError('Only a completed evaluation can be reviewed. This one was blocked.')
        field, option, status = self.current(attrs, 'field'), self.current(attrs, 'engineering_option'), self.current(attrs, 'decision_status')
        if field and option:
            raise serializers.ValidationError('Choose either a field or an engineering option, not both.')
        if status == 'approved':
            target, label = (field, 'field') if ev.stage == 'stage_one' else (option, 'engineering option')
            if target is None:
                raise serializers.ValidationError(f'An approved decision needs the official {label}.')
        if (ev.stage == 'stage_one' and option) or (ev.stage == 'stage_two' and field):
            raise serializers.ValidationError('The chosen item does not match the stage of the evaluation.')
        for t in (field, option):
            if t is not None and t.placement_cycle_id != ev.placement_cycle_id:
                raise serializers.ValidationError('The chosen item is not offered in the evaluation\'s cycle.')
        return attrs


class PlacementViewSet(viewsets.ModelViewSet):
    permission_classes = [role_required(Role.PLACEMENT)]
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']
    resource = ''

    def audit(self, verb, obj, **ctx):
        AuditLog.record(f'placement_{self.resource}_{verb}', actor=self.request.user, resource_type=type(obj).__name__, resource_id=obj.pk, **ctx)

    def perform_create(self, serializer):
        self.audit('created', self.save_new(serializer))

    def save_new(self, serializer):
        return serializer.save()

    def perform_update(self, serializer):
        before = {k: getattr(serializer.instance, k) for k in serializer.validated_data}
        obj = serializer.save()
        changed = sorted(k for k, v in serializer.validated_data.items() if before[k] != v)
        if changed:
            self.audit('updated', obj, fields=changed)

    def perform_destroy(self, instance):
        pk, kind = instance.pk, type(instance).__name__
        try:
            instance.delete()
        except ProtectedError:
            raise serializers.ValidationError('This record is used by other records, so it cannot be deleted. Close or deactivate it instead.')
        AuditLog.record(f'placement_{self.resource}_deleted', actor=self.request.user, resource_type=kind, resource_id=pk)


def simple(resource_name, serializer, queryset):
    class V(PlacementViewSet):
        resource = resource_name
        serializer_class = serializer

        def get_queryset(self):
            qs = queryset()
            p = self.request.query_params
            for param in ('placement_cycle', 'eligibility_policy'):
                if param in p and hasattr(qs.model, param):
                    qs = qs.filter(**{param: p[param]})
            return qs
    return V


class SelectionViewSet(simple('selection', SelectionSerializer, lambda: m.StudentFieldSelection.objects.select_related('student__user', 'field', 'placement_cycle').order_by('student__student_number'))):
    def save_new(self, serializer):
        return serializer.save(recorded_by=self.request.user, recorded_at=timezone.now())


class DecisionViewSet(simple('decision', DecisionSerializer, lambda: m.PlacementDecision.objects.select_related('evaluation__student__user').order_by('-decision_date'))):
    def save_new(self, serializer):
        d = serializer.save(decided_by=self.request.user, decision_date=timezone.now())
        self.notify(d)
        return d

    def perform_update(self, serializer):
        d = serializer.save(decided_by=self.request.user, decision_date=timezone.now())
        self.audit('updated', d)
        self.notify(d)

    def notify(self, d):
        label = {'approved': 'approved', 'not_approved': 'not approved', 'deferred': 'deferred for review'}[d.decision_status]
        notify(d.evaluation.student.user, 'Official placement decision recorded', f'An official decision was recorded for your selection guidance: {label}. Open Selection Guidance to read it.', 'placement_decision')

    def perform_destroy(self, instance):
        raise serializers.ValidationError('An official decision is kept as a record and cannot be deleted.')


class EvaluationViewSet(viewsets.ReadOnlyModelViewSet):
    """Evaluations of all students, for review. Read only."""
    permission_classes = [role_required(Role.PLACEMENT)]

    def get_serializer_class(self):
        return None

    def list(self, request):
        from rest_framework.response import Response
        qs = m.EligibilityEvaluation.objects.select_related('student__user', 'policy_version__eligibility_policy', 'placement_cycle').order_by('-evaluated_at')
        p = request.query_params
        for key, lookup in (('stage', 'stage'), ('status', 'evaluation_status'), ('outcome', 'outcome')):
            if key in p:
                qs = qs.filter(**{lookup: p[key]})
        return Response([self.row(e) for e in qs[:300]])

    def retrieve(self, request, pk=None):
        from django.http import Http404
        from rest_framework.response import Response
        e = m.EligibilityEvaluation.objects.select_related('student__user', 'policy_version__eligibility_policy', 'placement_cycle').filter(pk=pk).first()
        if e is None:
            raise Http404
        row = self.row(e)
        row['snapshot'] = e.criteria_snapshot
        row['recommendations'] = [{'explanation': r.explanation} for r in e.recommendations.order_by('created_at', 'pk')]
        return Response(row)

    @staticmethod
    def row(e):
        decision = getattr(e, 'decision', None) if hasattr(e, 'decision') else None
        return {'evaluation_id': str(e.pk), 'student_number': e.student.student_number, 'student_name': e.student.user.full_name,
                'cycle_name': e.placement_cycle.cycle_name, 'stage': e.stage, 'status': e.evaluation_status, 'outcome': e.outcome,
                'policy': f'{e.policy_version.eligibility_policy.policy_name} v{e.policy_version.version_number}' if e.policy_version else None,
                'evaluated_at': e.evaluated_at, 'decision_status': decision.decision_status if decision else None,
                'decision_id': str(decision.pk) if decision else None}


router = SimpleRouter()
router.register('cycles', simple('cycle', CycleSerializer, lambda: m.PlacementCycle.objects.order_by('-academic_year', 'cycle_name')), basename='cycles')
router.register('fields', simple('field', FieldSerializer, lambda: m.AcademicField.objects.select_related('placement_cycle').order_by('field_code')), basename='fields')
router.register('engineering-options', simple('engineering-option', OptionSerializer, lambda: m.EngineeringProgrammeOption.objects.select_related('placement_cycle').order_by('programme_code')), basename='engineering-options')
router.register('policies', simple('policy', PolicySerializer, lambda: m.EligibilityPolicy.objects.order_by('stage', 'policy_name')), basename='policies')
router.register('policy-versions', simple('policy-version', VersionSerializer, lambda: m.PolicyVersion.objects.select_related('eligibility_policy', 'placement_cycle').order_by('-effective_from')), basename='policy-versions')
router.register('selections', SelectionViewSet, basename='selections')
router.register('evaluations', EvaluationViewSet, basename='evaluations')
router.register('decisions', DecisionViewSet, basename='decisions')


class StudentChoicesView(APIView):
    """Students that personnel can pick when recording a selection. Names and numbers only."""
    permission_classes = [role_required(Role.PLACEMENT)]

    def get(self, request):
        rows = Student.objects.select_related('user').order_by('student_number')[:3000]
        return Response([{'student_id': str(s.pk), 'label': f'{s.student_number}, {s.user.full_name}'} for s in rows])

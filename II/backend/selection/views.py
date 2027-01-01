"""Selection advice for students (FR-40 to FR-47, SUC-008, SUC-009). Own data only; no other role can reach these endpoints."""
import json
from decimal import Decimal

from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import serializers, status
from rest_framework.exceptions import NotFound
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student
from accounts.models import AuditLog, Role
from accounts.permissions import role_required
from . import engine
from .models import (EntryPoint, OptionCriterion, SelectionAdvice, SelectionOption, SelectionProfileItem, SelectionRequest, SelectionResultInput)

DISCLAIMER = ('This is advice only. It is not a placement decision and does not guarantee admission. '
              'Placement is decided by the university outside this system.')
STAGE_OF = {Student.FIRST_YEAR: 1, Student.PRE_ENGINEERING: 2}
SOURCES = {1: (SelectionResultInput.GRADE_12, SelectionResultInput.FIRST_SEMESTER),
           2: (SelectionResultInput.SECOND_SEMESTER, SelectionResultInput.FIRST_SEMESTER)}
REQUIRED = {1: 'Grade 12 results or first-semester results', 2: 'second-semester results'}
OPEN = (SelectionRequest.DRAFT, SelectionRequest.NEEDS_INFORMATION)


def student_of(request):
    s = Student.objects.filter(user=request.user).first()
    if s is None:
        raise NotFound('No student profile is linked to this account.')
    return s


def active_options(stage):
    return SelectionOption.objects.filter(stage=stage, is_active=True).prefetch_related('criteria').order_by('name')


def vocabulary(stage):
    subjects, topics = set(), set()
    for c in OptionCriterion.objects.filter(selection_option__stage=stage, selection_option__is_active=True):
        (subjects if c.criterion_type in (OptionCriterion.SUBJECT, OptionCriterion.MINIMUM) else topics).add(c.criterion_value)
    return sorted(subjects), sorted(topics)


def request_data(r, with_advice=True):
    out = {'id': str(r.pk), 'stage': r.stage, 'status': r.request_status, 'created_at': r.created_at, 'stream': r.stream,
           'student_points': None if r.student_points is None else float(r.student_points),
           'results': [{'result_source': x.result_source, 'subject': x.subject, 'score': float(x.score), 'maximum_score': float(x.maximum_score)}
                       for x in r.results.all()],
           'profile': [{'item_type': x.item_type, 'topic': x.topic} for x in r.profile_items.all()],
           'disclaimer': DISCLAIMER}
    if with_advice:
        out['advice'] = []
        for a in r.advice.select_related('selection_option').order_by('rank_order'):
            why = json.loads(a.reasons)
            out['advice'].append({'rank': a.rank_order, 'option': {'id': str(a.selection_option_id), 'name': a.selection_option.name,
                                                                   'description': a.selection_option.description,
                                                                   'source_note': a.selection_option.source_note},
                                  'match_score': float(a.match_score), 'reasons_for': why['for'], 'reasons_against': why['against'],
                                  'coverage': why['coverage'], 'not_checked': why['not_checked'], 'parts': why.get('parts'),
                                  'entry': {**(why.get('entry') or {}), 'result': a.entry_result,
                                            'estimate_is_an_estimate': 'This is an estimate from earlier years. It does not promise admission.'},
                                  'rule_version': a.rule_version})
    return out


def entry_scales(stage):
    """The way the newest entry point of each option is measured, so that the student enters points on the same scale."""
    seen = {}
    for e in EntryPoint.objects.filter(selection_option__stage=stage, selection_option__is_active=True).order_by('entry_year'):
        seen[e.selection_option_id] = (e.measurement, float(e.maximum_points))
    return sorted({m: mx for m, mx in seen.values()}.items())  # [(measurement, maximum)]


def eligibility(student):
    stage = STAGE_OF.get(student.study_stage)
    if stage is None:
        return None, 'Selection advice is for first-year students (fields) and Pre-Engineering students (departments). It does not apply to you.'
    return stage, None


class OverviewView(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def get(self, request):
        s = student_of(request)
        stage, why = eligibility(s)
        if stage is None:
            return Response({'eligible': False, 'reason': why, 'disclaimer': DISCLAIMER})
        options = list(active_options(stage))
        subjects, topics = vocabulary(stage)
        mine = SelectionRequest.objects.filter(student=s).exclude(request_status=SelectionRequest.CANCELLED).order_by('-created_at')
        open_one = mine.filter(request_status__in=OPEN).first()
        latest = mine.filter(request_status=SelectionRequest.ADVICE_AVAILABLE).first()
        return Response({
            'eligible': True, 'stage': stage, 'kind': 'fields' if stage == 1 else 'departments', 'disclaimer': DISCLAIMER,
            'options_available': bool(options),
            'options': [{'id': str(o.pk), 'name': o.name, 'description': o.description, 'source_note': o.source_note} for o in options],
            'sources': list(SOURCES[stage]), 'required': REQUIRED[stage], 'streams': ['natural', 'social'] if stage == 1 else [],
            'entry_scales': entry_scales(stage), 'rule_version': engine.rule_version(),
            'source_weights': {k: float(v) for k, v in engine.source_weights(stage).items()}, 'subjects': subjects, 'topics': topics,
            'open_request': request_data(open_one, False) if open_one else None,
            'latest_advice': request_data(latest) if latest else None,
            'history': [{'id': str(r.pk), 'created_at': r.created_at, 'stage': r.stage, 'status': r.request_status} for r in mine],
        })


class RequestsView(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def get(self, request):
        s = student_of(request)
        rows = SelectionRequest.objects.filter(student=s).exclude(request_status=SelectionRequest.CANCELLED).order_by('-created_at')
        return Response({'requests': [request_data(r) for r in rows]})

    def post(self, request):
        s = student_of(request)
        stage, why = eligibility(s)
        if stage is None:
            return Response({'detail': why}, status=status.HTTP_403_FORBIDDEN)
        if not active_options(stage).exists():
            return Response({'detail': 'The information about the options is not available yet.'}, status=status.HTTP_409_CONFLICT)
        r = SelectionRequest.objects.filter(student=s, request_status__in=OPEN).first()
        created = r is None
        if created:
            r = SelectionRequest.objects.create(student=s, stage=stage)
            AuditLog.record('selection_request_created', actor=request.user, resource_type='SelectionRequest', resource_id=r.pk)
        return Response(request_data(r), status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)


class ResultSerializer(serializers.Serializer):
    result_source = serializers.ChoiceField(choices=list(SelectionResultInput.SOURCES))
    subject = serializers.CharField(max_length=80)
    score = serializers.DecimalField(max_digits=5, decimal_places=2, min_value=Decimal('0'))
    maximum_score = serializers.DecimalField(max_digits=5, decimal_places=2, min_value=Decimal('0.01'))


class ProfileSerializer(serializers.Serializer):
    item_type = serializers.ChoiceField(choices=list(SelectionProfileItem.TYPES))
    topic = serializers.CharField(max_length=80)


class DraftSerializer(serializers.Serializer):
    results = ResultSerializer(many=True, max_length=60)
    profile = ProfileSerializer(many=True, max_length=60)
    stream = serializers.ChoiceField(choices=['natural', 'social'], required=False, allow_blank=True)
    student_points = serializers.DecimalField(max_digits=6, decimal_places=2, min_value=Decimal('0'), required=False, allow_null=True)


def bad(message):
    return Response({'detail': message}, status=status.HTTP_400_BAD_REQUEST)


def own_request(request, pk):
    return get_object_or_404(SelectionRequest, pk=pk, student=student_of(request))


class RequestView(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def get(self, request, pk):
        return Response(request_data(own_request(request, pk)))

    @transaction.atomic
    def put(self, request, pk):
        r = own_request(request, pk)
        if r.request_status not in OPEN:
            return bad('This request can no longer be changed. Start a new one.')
        form = DraftSerializer(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        subjects, topics = vocabulary(r.stage)
        seen = set()
        for x in d['results']:
            if x['result_source'] not in SOURCES[r.stage]:
                return bad('This kind of result is not used for your advice.')
            if x['subject'] not in subjects:
                return bad(f'Choose the subject "{x["subject"]}" from the list.')
            if x['score'] > x['maximum_score']:
                return bad('A result cannot be higher than its maximum.')
            if (x['result_source'], x['subject']) in seen:
                return bad(f'{x["subject"]} is entered twice for the same kind of result.')
            seen.add((x['result_source'], x['subject']))
        kinds = {}
        for x in d['profile']:
            if x['topic'] not in topics:
                return bad(f'Choose the topic "{x["topic"]}" from the list.')
            if x['item_type'] in kinds.setdefault(x['topic'], set()):
                return bad(f'{x["topic"]} is chosen twice.')
            kinds[x['topic']].add(x['item_type'])
        for topic, k in kinds.items():
            if 'weakness' in k and k & {'interest', 'strength'}:
                return bad(f'{topic} cannot be both a weakness and an interest or strength.')
        if d.get('stream') and r.stage != 1:
            return bad('The stream applies to first-year students only.')
        r.stream = d.get('stream', r.stream)
        r.student_points = d['student_points'] if 'student_points' in d else r.student_points
        r.save(update_fields=['stream', 'student_points'])
        r.results.all().delete()
        r.profile_items.all().delete()
        SelectionResultInput.objects.bulk_create([SelectionResultInput(selection_request=r, **x) for x in d['results']])
        SelectionProfileItem.objects.bulk_create([SelectionProfileItem(selection_request=r, **x) for x in d['profile']])
        return Response(request_data(r, False))

    def delete(self, request, pk):
        r = own_request(request, pk)
        if r.request_status != SelectionRequest.DRAFT:
            return bad('Only a draft can be cancelled.')
        r.request_status = SelectionRequest.CANCELLED
        r.save(update_fields=['request_status'])
        return Response(status=status.HTTP_204_NO_CONTENT)


class SubmitView(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    @transaction.atomic
    def post(self, request, pk):
        r = own_request(request, pk)
        if r.request_status not in OPEN:
            return bad('This request was already submitted.')
        r.request_status = SelectionRequest.SUBMITTED
        results = [{'subject': x.subject, 'score': x.score, 'maximum_score': x.maximum_score, 'source': x.result_source}
                   for x in r.results.all()]
        profile = list(r.profile_items.all())
        missing = []
        if not any(x['source'] in (SOURCES[r.stage][:1] if r.stage == 2 else SOURCES[1]) for x in results):
            missing.append(f'Enter your {REQUIRED[r.stage]}.')
        if not profile:
            missing.append('Choose at least one interest, strength or weakness.')
        if r.stage == 1 and not r.stream and active_options(1).exclude(required_stream='').exists():
            missing.append('Select your stream (natural or social), because some fields are open to one stream only.')
        if missing:
            return self.needs_information(request, r, missing)
        options = [(o, [{'criterion_type': c.criterion_type, 'criterion_value': c.criterion_value, 'minimum_score': c.minimum_score,
                         'weight': c.weight} for c in o.criteria.all()]) for o in active_options(r.stage)
                   if r.stage == 2 or o.required_stream in ('', r.stream)]  # FR-47: fields closed to the stream are left out
        if not options:
            return Response({'detail': 'The information about the options is not available yet.'}, status=status.HTTP_409_CONFLICT)
        r.request_status = SelectionRequest.COMPARING
        pick = lambda t: {p.topic for p in profile if p.item_type == t}  # noqa: E731
        ranked = engine.rank(options, results, pick('interest'), pick('strength'), pick('weakness'), engine.source_weights(r.stage))
        if ranked is None:
            wanted = sorted({c['criterion_value'] for _, cs in options for c in cs if c['criterion_type'] in ('subject', 'minimum_result')})
            return self.needs_information(request, r, [
                'Too few of the options\' criteria could be checked with what you entered. Enter results for: ' + ', '.join(wanted) + '.'])
        r.advice.all().delete()
        for i, (option, row) in enumerate(ranked, 1):
            entry = engine.entry_estimate([(e.entry_year, e.points, e.maximum_points, e.measurement) for e in option.entry_points.all()],
                                          r.student_points)
            SelectionAdvice.objects.create(
                selection_request=r, selection_option=option, rank_order=i, match_score=row['score'], entry_estimate_low=entry['low'],
                entry_estimate_high=entry['high'], entry_result=entry['result'], rule_version=engine.rule_version(),
                reasons=json.dumps({'for': row['for'], 'against': row['against'], 'coverage': float(row['coverage']),
                                    'not_checked': row['not_checked'], 'parts': row['parts'], 'entry': entry}))
        r.request_status = SelectionRequest.ADVICE_AVAILABLE
        r.save(update_fields=['request_status'])
        AuditLog.record('selection_advice_created', actor=request.user, resource_type='SelectionRequest', resource_id=r.pk)
        return Response(request_data(r), status=status.HTTP_201_CREATED)

    def needs_information(self, request, r, missing):
        r.request_status = SelectionRequest.NEEDS_INFORMATION
        r.save(update_fields=['request_status'])
        return Response({**request_data(r, False), 'missing': missing, 'detail': missing[0]}, status=status.HTTP_422_UNPROCESSABLE_ENTITY)

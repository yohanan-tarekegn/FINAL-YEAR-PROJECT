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
from .models import (OptionCriterion, SelectionAdvice, SelectionOption, SelectionProfileItem, SelectionRequest, SelectionResultInput)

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
    out = {'id': str(r.pk), 'stage': r.stage, 'status': r.request_status, 'created_at': r.created_at,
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
                                  'coverage': why['coverage'], 'not_checked': why['not_checked']})
    return out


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
            'sources': list(SOURCES[stage]), 'required': REQUIRED[stage], 'subjects': subjects, 'topics': topics,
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
        if missing:
            return self.needs_information(request, r, missing)
        options = [(o, [{'criterion_type': c.criterion_type, 'criterion_value': c.criterion_value, 'minimum_score': c.minimum_score,
                         'weight': c.weight} for c in o.criteria.all()]) for o in active_options(r.stage)]
        if not options:
            return Response({'detail': 'The information about the options is not available yet.'}, status=status.HTTP_409_CONFLICT)
        r.request_status = SelectionRequest.COMPARING
        pick = lambda t: {p.topic for p in profile if p.item_type == t}  # noqa: E731
        ranked = engine.rank(options, results, pick('interest'), pick('strength'), pick('weakness'))
        if ranked is None:
            wanted = sorted({c['criterion_value'] for _, cs in options for c in cs if c['criterion_type'] in ('subject', 'minimum_result')})
            return self.needs_information(request, r, [
                'Too few of the options\' criteria could be checked with what you entered. Enter results for: ' + ', '.join(wanted) + '.'])
        r.advice.all().delete()
        for i, (option, row) in enumerate(ranked, 1):
            SelectionAdvice.objects.create(selection_request=r, selection_option=option, rank_order=i, match_score=row['score'],
                                           reasons=json.dumps({'for': row['for'], 'against': row['against'],
                                                               'coverage': float(row['coverage']), 'not_checked': row['not_checked']}))
        r.request_status = SelectionRequest.ADVICE_AVAILABLE
        r.save(update_fields=['request_status'])
        AuditLog.record('selection_advice_created', actor=request.user, resource_type='SelectionRequest', resource_id=r.pk)
        return Response(request_data(r), status=status.HTTP_201_CREATED)

    def needs_information(self, request, r, missing):
        r.request_status = SelectionRequest.NEEDS_INFORMATION
        r.save(update_fields=['request_status'])
        return Response({**request_data(r, False), 'missing': missing, 'detail': missing[0]}, status=status.HTTP_422_UNPROCESSABLE_ENTITY)

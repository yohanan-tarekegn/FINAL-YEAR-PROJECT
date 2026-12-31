from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import Role
from accounts.permissions import role_required
from students.dashboard import advanced_features
from .models import StudyPlanItem
from .student_views import ItemSerializer, item_payload

# Figure 4.4: study-plan item lifecycle. Completed and cancelled are final.
TRANSITIONS = {
    'not_started': {'in_progress', 'cancelled'},
    'in_progress': {'completed', 'deferred', 'cancelled'},
    'deferred': {'not_started', 'in_progress'},
    'completed': set(),
    'cancelled': set(),
}


class StatusSerializer(serializers.Serializer):
    completion_status = serializers.ChoiceField(list(TRANSITIONS))


class StudyPlanItemView(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def patch(self, request, item_id):
        # Another student's item is a 404, so its existence is not revealed (FR-16).
        item = get_object_or_404(StudyPlanItem.objects.select_related('study_plan__student__curriculum_version__programme__department'),
                                 pk=item_id, study_plan__student__user=request.user)
        if not advanced_features(item.study_plan.student)['study_plan']:
            return Response({'detail': 'Study planning is not enabled for your department.'}, status=403)
        new = request.data.get('completion_status')
        edits = {k: v for k, v in request.data.items() if k != 'completion_status'}
        if not edits and new is None:
            return Response({'detail': 'Nothing to change.'}, status=400)
        if new is not None:
            form = StatusSerializer(data={'completion_status': new})
            form.is_valid(raise_exception=True)
            new = form.validated_data['completion_status']
            if new not in TRANSITIONS[item.completion_status]:
                return Response({'detail': f'A task cannot move from {item.completion_status.replace("_", " ")} '
                                           f'to {new.replace("_", " ")}.'}, status=400)
        if edits:
            if item.completion_status in ('completed', 'cancelled'):
                return Response({'detail': 'A completed or cancelled task can no longer be edited.'}, status=400)
            form = ItemSerializer(data=edits, partial=True, context={'student': item.study_plan.student, 'period': item.study_plan.academic_period, 'item': item})
            form.is_valid(raise_exception=True)
            for k, v in form.validated_data.items():
                setattr(item, 'offering_id' if k == 'offering' else k, v)
        if new is not None:
            item.completion_status = new
        item.save()
        return Response(item_payload(item))

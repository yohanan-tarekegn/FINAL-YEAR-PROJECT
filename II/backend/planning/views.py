from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import Role
from accounts.permissions import role_required
from students.dashboard import advanced_features
from .models import StudyPlanItem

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
        item = get_object_or_404(StudyPlanItem.objects.select_related('study_plan__student__programme__department'),
                                 pk=item_id, study_plan__student__user=request.user)
        if not advanced_features(item.study_plan.student)['study_plan']:
            return Response({'detail': 'Study planning is not enabled for your department.'}, status=403)
        form = StatusSerializer(data=request.data)
        form.is_valid(raise_exception=True)
        new = form.validated_data['completion_status']
        if new not in TRANSITIONS[item.completion_status]:
            return Response({'detail': f'A task cannot move from {item.completion_status.replace("_", " ")} '
                                       f'to {new.replace("_", " ")}.'}, status=400)
        item.completion_status = new
        item.save(update_fields=['completion_status'])
        return Response({'study_plan_item_id': str(item.study_plan_item_id), 'completion_status': new})

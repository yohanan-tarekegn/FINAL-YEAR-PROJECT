from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student
from accounts.models import Role
from accounts.permissions import role_required
from . import guidance
from .models import AdvisingRecommendation, AdvisingSession


class StudentAdvisingBase(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def student(self, request):
        return (Student.objects.select_related('programme__department', 'curriculum_version').filter(user=request.user).first())


class AdvisingView(StudentAdvisingBase):
    """The student's own advisor, recommendations and session dates. Session summaries are the advisor's notes and are not shown."""

    def get(self, request):
        student = self.student(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        a = guidance.current_advisor(student)
        return Response({
            'advisor': {'name': a.advisor_staff.user.full_name, 'assigned_from': a.assigned_from} if a else None,
            'topics': [{'topic': t, 'label': l} for t, l in guidance.TOPICS],
            'recommendations': [{'recommendation_text': r.recommendation_text, 'recommendation_type': r.recommendation_type,
                                 'created_at': r.created_at, 'advisor': r.advising_session.advisor_staff.user.full_name if r.advising_session else None}
                                for r in AdvisingRecommendation.objects.filter(student=student).select_related('advising_session__advisor_staff__user').order_by('-created_at')],
            'sessions': [{'session_datetime': s.session_datetime, 'advisor': s.advisor_staff.user.full_name}
                         for s in AdvisingSession.objects.filter(student=student).select_related('advisor_staff__user').order_by('-session_datetime')[:20]]})


class GuidanceView(StudentAdvisingBase):
    def post(self, request):
        student = self.student(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        try:
            return Response(guidance.build(student, request.data.get('topic')))
        except ValueError as e:
            return Response({'detail': str(e)}, status=400)

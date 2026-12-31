from django.utils import timezone
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student
from .models import Notification
from .notifications import sync_study_reminders


def payload(n):
    return {'notification_id': str(n.pk), 'title': n.title, 'message': n.message, 'notification_type': n.notification_type,
            'read': n.read_at is not None, 'created_at': n.created_at}


class NotificationsView(APIView):
    """Only the signed-in user's own notifications."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        student = Student.objects.filter(user=request.user).select_related('curriculum_version__programme__department').first()
        if student:
            sync_study_reminders(student)
        mine = Notification.objects.filter(user=request.user)
        return Response({'unread': mine.filter(read_at__isnull=True).count(),
                         'notifications': [payload(n) for n in mine.order_by('-created_at')[:100]]})


class ReadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, notification_id):
        n = Notification.objects.filter(pk=notification_id, user=request.user).first()
        if n is None:
            return Response({'detail': 'Not found.'}, status=404)
        if n.read_at is None:
            n.read_at = timezone.now()
            n.save(update_fields=['read_at'])
        return Response(payload(n))


class ReadAllView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        count = Notification.objects.filter(user=request.user, read_at__isnull=True).update(read_at=timezone.now())
        return Response({'marked': count})

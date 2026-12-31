from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student
from .models import Role
from .paging import paginate
from .permissions import role_required
from .models import Notification
from .notifications import sync_study_reminders


def payload(n):
    return {'notification_id': str(n.pk), 'message': n.message, 'notification_type': n.notification_type, 'read': n.is_read, 'created_at': n.created_at}


class NotificationsView(APIView):
    """Only the signed-in student's own notifications (FR-73)."""
    permission_classes = [role_required(Role.STUDENT)]

    def get(self, request):
        student = Student.objects.filter(user=request.user).select_related('curriculum_version__programme__department').first()
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        sync_study_reminders(student)
        mine = Notification.objects.filter(student=student)
        page, paging = paginate(request, mine.order_by('-created_at'))
        return Response({'unread': mine.filter(is_read=False).count(), 'paging': paging,
                         'notifications': [payload(n) for n in page]})


class ReadView(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def post(self, request, notification_id):
        n = Notification.objects.filter(pk=notification_id, student__user=request.user).first()
        if n is None:
            return Response({'detail': 'Not found.'}, status=404)
        if not n.is_read:
            n.is_read = True
            n.save(update_fields=['is_read'])
        return Response(payload(n))


class ReadAllView(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def post(self, request):
        return Response({'marked': Notification.objects.filter(student__user=request.user, is_read=False).update(is_read=True)})

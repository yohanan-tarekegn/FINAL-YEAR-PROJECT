"""Creating notifications (FR-86 to FR-88). A notification is addressed to one user and only that user can read it (FR-90)."""
from datetime import date, timedelta

from .models import Notification

STUDY_REMINDER_DAYS = 2  # a study task is reminded about when it is planned to start within this many days


def notify(user, title, message, kind):
    return Notification.objects.create(user=user, title=title[:140], message=message, notification_type=kind)


def sync_study_reminders(student, today=None):
    """Creates one reminder per open study task that starts soon or is late (FR-88). Safe to call repeatedly."""
    from planning.models import StudyPlanItem
    from students.dashboard import advanced_features
    if not advanced_features(student)['study_plan']:
        return 0
    from django.utils import timezone
    today = today or timezone.localdate()
    items = (StudyPlanItem.objects.filter(study_plan__student=student,
                                          planned_start__date__lte=today + timedelta(days=STUDY_REMINDER_DAYS))
             .exclude(item_status__in=('completed', 'cancelled')))
    made = 0
    for item in items:
        day = timezone.localtime(item.planned_start).date()
        title = f'Study task planned for {day:%d %b}: {item.task}'[:140]
        if not Notification.objects.filter(user=student.user, notification_type='study_reminder', title=title).exists():
            notify(student.user, title, 'This task in your study plan starts soon or its planned start has passed.', 'study_reminder')
            made += 1
    return made

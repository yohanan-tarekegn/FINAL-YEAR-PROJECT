"""Creating notifications (FR-86 to FR-88). A notification is addressed to one user and only that user can read it (FR-90)."""
from datetime import date, timedelta

from .models import Notification

STUDY_REMINDER_DAYS = 2  # a study task is reminded about when it is planned to start within this many days


def notify(student, message, kind):
    return Notification.objects.create(student=student, message=message, notification_type=kind)


def notify_schedule(offerings, text):
    """FR-72: tells every student registered in the given offerings that the published schedule changed."""
    from academic.models import Student, StudentCourse
    ids = StudentCourse.objects.filter(course_offering__in=offerings).exclude(course_status=StudentCourse.DROPPED).values_list('student_id', flat=True)
    for student in Student.objects.filter(pk__in=set(ids)):
        notify(student, text, Notification.SCHEDULE)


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
        text = f'Study task planned for {day:%d %b}: {item.task}'
        if not Notification.objects.filter(student=student, notification_type=Notification.REMINDER, message=text).exists():
            notify(student, text, Notification.REMINDER)
            made += 1
    return made

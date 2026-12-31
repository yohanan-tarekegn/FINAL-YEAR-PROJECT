"""Version 6: notifications belong to a student (Table 4.13): no title, a read flag instead of a read time, four types.
The title is kept by joining it to the message. A notification addressed to an account that is not a student has no place
in the new table and is removed; before this phase the system created none for staff (only test data did)."""
import django.db.models.deletion
from django.db import migrations, models

TYPES = {'study_reminder': 'reminder', 'early_warning': 'warning'}


def carry_over(apps, schema_editor):
    Notification, Student = apps.get_model('accounts', 'Notification'), apps.get_model('academic', 'Student')
    for n in Notification.objects.all():
        student = Student.objects.filter(user_id=n.user_id).first()
        if student is None:
            n.delete()
            continue
        n.student_id = student.pk
        n.message = f'{n.title}. {n.message}'.strip() if n.title and n.title not in n.message else n.message
        n.is_read = n.read_at is not None
        n.notification_type = TYPES.get(n.notification_type, n.notification_type)[:20]
        n.save()


class Migration(migrations.Migration):
    dependencies = [('accounts', '0005_v6_accounts'), ('academic', '0008_drop_old_record_tables')]

    operations = [
        migrations.AddField('notification', 'student', models.ForeignKey(null=True, on_delete=django.db.models.deletion.CASCADE, related_name='notifications', to='academic.student')),
        migrations.AddField('notification', 'is_read', models.BooleanField(default=False)),
        migrations.RunPython(carry_over, migrations.RunPython.noop),
        migrations.RemoveField('notification', 'user'),
        migrations.RemoveField('notification', 'title'),
        migrations.RemoveField('notification', 'read_at'),
        migrations.AlterField('notification', 'student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='notifications', to='academic.student')),
        migrations.AlterField('notification', 'notification_type', models.CharField(max_length=20)),
    ]

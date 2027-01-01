"""Version 9: the timetable links lecturers, nobody assigns them.

The time of each existing link is kept (`assigned_at` becomes `linked_at`). `assigned_by` is removed because v9 has no assigning person.
The lecturer of a class row is held on the row until the timetable is published. Existing rows get an empty lecturer and stay as they are."""
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('academic', '0009_v6_remove_extra_columns')]

    operations = [
        migrations.RenameField('lecturerassignment', 'assigned_at', 'linked_at'),
        migrations.RemoveField('lecturerassignment', 'assigned_by'),
        migrations.AddField('scheduleevent', 'lecturer_email', models.EmailField(blank=True, default='', max_length=254)),
    ]

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    """A prediction run now points at a StudentCourse. The ids are the same as the old registrations' (see academic 0007)."""

    dependencies = [('academic', '0007_student_reported_data'), ('predictions', '0001_initial')]

    operations = [
        migrations.RenameField('predictionrun', 'registration', 'student_course'),
        migrations.AlterField('predictionrun', 'student_course', models.ForeignKey(
            blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='prediction_runs', to='academic.studentcourse')),
    ]

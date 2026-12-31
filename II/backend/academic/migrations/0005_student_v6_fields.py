import django.utils.timezone
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('academic', '0004_timetableevent')]

    operations = [
        migrations.AddField(model_name='student', name='study_stage', field=models.CharField(
            choices=[('first_year', 'First-year'), ('pre_engineering', 'Pre-Engineering'), ('programme', 'Programme student')],
            default='programme', max_length=25)),
        migrations.AddField(model_name='student', name='visibility_accepted_at', field=models.DateTimeField(
            default=django.utils.timezone.now), preserve_default=False),
        migrations.AlterField(model_name='student', name='academic_status', field=models.CharField(default='Active', max_length=30)),
        migrations.AlterField(model_name='student', name='programme', field=models.ForeignKey(
            blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='students', to='academic.programme')),
    ]

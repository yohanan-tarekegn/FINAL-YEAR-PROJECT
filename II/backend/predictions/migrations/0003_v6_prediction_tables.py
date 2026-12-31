"""Version 6: the prediction tables follow Table 4.10 (PredictionRequest replaces PredictionRun, results get probability and
class fields, RiskIndicator is new, versions record algorithm, threshold and training time). Existing rows are carried over.
The old free-text `explanation_summary` has no column in Table 4.10 and is dropped; before this phase only fictional
sample rows could hold one."""
import django.db.models.deletion
from django.db import migrations, models
from django.utils import timezone
import uuid

TASKS = {'course_risk': ('course_level', 'classification'), 'semester_performance': ('semester_level', 'regression')}


def carry_over(apps, schema_editor):
    Model, Version, Request, Result = (apps.get_model('predictions', n) for n in ('PredictionModel', 'ModelVersion', 'PredictionRequest', 'PredictionResult'))
    for m in Model.objects.all():
        m.task_type, m.learning_type = TASKS.get(m.task_type, (m.task_type, 'classification'))
        m.save()
    for v in Version.objects.all():
        v.algorithm = 'not recorded'
        v.evaluation_summary = v.evaluation_summary or {}
        v.save()
    for r in Request.objects.all():
        r.requested_at = r.prediction_time
        r.save()
    for res in Result.objects.select_related('prediction_request'):
        res.created_at = res.prediction_request.executed_at or res.prediction_request.prediction_time
        res.predicted_gpa = res.predicted_value
        res.risk_probability = res.confidence_or_probability
        res.risk_class = res.predicted_category or ('at_risk' if res.is_early_warning else None)
        res.save()


class Migration(migrations.Migration):
    dependencies = [('academic', '0008_drop_old_record_tables'), ('predictions', '0002_student_course')]

    operations = [
        migrations.RenameModel('PredictionRun', 'PredictionRequest'),
        migrations.RenameField('predictionrequest', 'prediction_run_id', 'prediction_request_id'),
        # models and versions
        migrations.AddField('predictionmodel', 'learning_type', models.CharField(max_length=20, default='classification')),
        migrations.AddField('modelversion', 'algorithm', models.CharField(max_length=50, default='not recorded')),
        migrations.AddField('modelversion', 'uses_external_factors', models.BooleanField(default=False)),
        migrations.AddField('modelversion', 'risk_threshold', models.DecimalField(max_digits=4, decimal_places=3, null=True, blank=True)),
        migrations.RenameField('modelversion', 'created_at', 'trained_at'),
        # requests
        migrations.AddField('predictionrequest', 'input_snapshot', models.JSONField(default=dict)),
        migrations.AddField('predictionrequest', 'requested_at', models.DateTimeField(null=True)),
        migrations.RenameField('predictionrequest', 'status', 'request_status'),
        migrations.AlterField('predictionrequest', 'model_version', models.ForeignKey(
            null=True, blank=True, on_delete=django.db.models.deletion.PROTECT, related_name='requests', to='predictions.modelversion')),
        migrations.AlterField('predictionrequest', 'student_course', models.ForeignKey(
            null=True, blank=True, on_delete=django.db.models.deletion.PROTECT, related_name='prediction_requests', to='academic.studentcourse')),
        migrations.AlterField('predictionrequest', 'student', models.ForeignKey(
            on_delete=django.db.models.deletion.PROTECT, related_name='prediction_requests', to='academic.student')),
        migrations.AlterField('predictionrequest', 'academic_period', models.ForeignKey(
            on_delete=django.db.models.deletion.PROTECT, related_name='prediction_requests', to='academic.academicperiod')),
        # results
        migrations.RemoveConstraint('predictionresult', 'prediction_probability_0_to_1'),
        migrations.AddField('predictionresult', 'risk_class', models.CharField(max_length=15, null=True, blank=True)),
        migrations.AddField('predictionresult', 'risk_probability', models.DecimalField(max_digits=4, decimal_places=3, null=True, blank=True)),
        migrations.AddField('predictionresult', 'predicted_gpa', models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)),
        migrations.AddField('predictionresult', 'created_at', models.DateTimeField(null=True)),
        migrations.RenameField('predictionresult', 'prediction_run', 'prediction_request'),
        migrations.RunPython(carry_over, migrations.RunPython.noop),
        migrations.RemoveField('predictionresult', 'predicted_value'),
        migrations.RemoveField('predictionresult', 'predicted_category'),
        migrations.RemoveField('predictionresult', 'confidence_or_probability'),
        migrations.RemoveField('predictionresult', 'explanation_summary'),
        migrations.AlterField('predictionresult', 'created_at', models.DateTimeField()),
        migrations.AlterField('predictionresult', 'prediction_request', models.OneToOneField(
            on_delete=django.db.models.deletion.CASCADE, related_name='result', to='predictions.predictionrequest')),
        migrations.AddConstraint('predictionresult', models.CheckConstraint(
            condition=models.Q(risk_probability__isnull=True) | models.Q(risk_probability__gte=0, risk_probability__lte=1), name='prediction_probability_0_to_1')),
        # requests: finish
        migrations.RemoveField('predictionrequest', 'prediction_time'),
        migrations.RemoveField('predictionrequest', 'executed_at'),
        migrations.AlterField('predictionrequest', 'requested_at', models.DateTimeField()),
        migrations.AlterField('predictionrequest', 'request_status', models.CharField(max_length=20)),
        # versions and models: finish
        migrations.AlterField('modelversion', 'algorithm', models.CharField(max_length=50)),
        migrations.AlterField('predictionmodel', 'learning_type', models.CharField(max_length=20)),
        migrations.RemoveField('modelversion', 'training_data_reference'),
        migrations.AlterField('modelversion', 'version_label', models.CharField(max_length=30)),
        migrations.AlterField('modelversion', 'evaluation_summary', models.JSONField(default=dict)),
        migrations.AlterField('modelversion', 'trained_at', models.DateTimeField()),
        migrations.RemoveField('predictionmodel', 'status'),
        migrations.RemoveField('predictionmodel', 'description'),
        migrations.AlterField('predictionmodel', 'task_type', models.CharField(max_length=20, unique=True)),
        migrations.CreateModel('RiskIndicator', fields=[
            ('risk_indicator_id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ('feature_name', models.CharField(max_length=60)), ('direction', models.CharField(max_length=10)),
            ('contribution', models.DecimalField(decimal_places=4, max_digits=6)), ('is_external', models.BooleanField(default=False)),
            ('prediction_result', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='indicators', to='predictions.predictionresult')),
        ]),
    ]

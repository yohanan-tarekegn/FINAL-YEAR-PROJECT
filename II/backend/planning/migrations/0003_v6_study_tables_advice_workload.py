"""Version 6: study planning follows Table 4.11 (availability belongs to the student, items link to the student's course,
planned start is a date-time, one plan per student and period), and AdviceRecord and WorkloadRecord are added.
Existing rows are carried over; a task without an estimate keeps a 60 minute duration because the column is now required."""
import uuid
from datetime import datetime, time

import django.db.models.deletion
from django.db import migrations, models
from django.utils import timezone


def carry_over(apps, schema_editor):
    Plan, Item, Avail = (apps.get_model('planning', n) for n in ('StudyPlan', 'StudyPlanItem', 'StudyAvailability'))
    StudentCourse = apps.get_model('academic', 'StudentCourse')
    # one plan per student and period: later plans are merged into the first
    seen = {}
    for plan in Plan.objects.order_by('created_at'):
        key = (plan.student_id, plan.academic_period_id)
        if key in seen:
            Item.objects.filter(study_plan=plan).update(study_plan=seen[key])
            plan.delete()
        else:
            seen[key] = plan
    for item in Item.objects.select_related('study_plan'):
        plan = item.study_plan
        start = item.planned_start
        item.planned_start_at = (timezone.make_aware(datetime.combine(start, time(8, 0))) if start else plan.created_at)
        item.duration_minutes = item.estimated_minutes or 60
        if item.offering_id:
            item.student_course = StudentCourse.objects.filter(student_id=plan.student_id, course_offering_id=item.offering_id).first()
        item.save()
    # availability follows the student: keep the slots of each student's newest plan that has any
    done = set()
    for plan in Plan.objects.order_by('-created_at'):
        if plan.student_id in done or not Avail.objects.filter(study_plan=plan).exists():
            continue
        done.add(plan.student_id)
        Avail.objects.filter(study_plan=plan).update(student_id=plan.student_id)
    Avail.objects.filter(student__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('planning', '0002_studyavailability'),
        ('academic', '0008_drop_old_record_tables'),
        ('predictions', '0002_student_course'),
    ]

    operations = [
        migrations.RemoveConstraint('studyplanitem', 'study_item_minutes_positive'),
        migrations.AddField('studyplanitem', 'planned_start_at', models.DateTimeField(null=True)),
        migrations.AddField('studyplanitem', 'duration_minutes', models.SmallIntegerField(null=True)),
        migrations.AddField('studyplanitem', 'student_course', models.ForeignKey(
            null=True, blank=True, on_delete=django.db.models.deletion.SET_NULL, related_name='study_items', to='academic.studentcourse')),
        migrations.AddField('studyavailability', 'student', models.ForeignKey(
            null=True, on_delete=django.db.models.deletion.CASCADE, related_name='study_availability', to='academic.student')),
        migrations.RunPython(carry_over, migrations.RunPython.noop),
        migrations.RemoveField('studyplanitem', 'planned_start'),
        migrations.RenameField('studyplanitem', 'planned_start_at', 'planned_start'),
        migrations.AlterField('studyplanitem', 'planned_start', models.DateTimeField()),
        migrations.AlterField('studyplanitem', 'duration_minutes', models.SmallIntegerField()),
        migrations.RemoveField('studyplanitem', 'planned_end'),
        migrations.RemoveField('studyplanitem', 'due_date'),
        migrations.RemoveField('studyplanitem', 'description'),
        migrations.RemoveField('studyplanitem', 'estimated_minutes'),
        migrations.RemoveField('studyplanitem', 'offering'),
        migrations.RenameField('studyplanitem', 'title', 'task'),
        migrations.AlterField('studyplanitem', 'task', models.CharField(max_length=200)),
        migrations.RenameField('studyplanitem', 'completion_status', 'item_status'),
        migrations.AlterField('studyplanitem', 'item_status', models.CharField(default='not_started', max_length=20)),
        migrations.AddConstraint('studyplanitem', models.CheckConstraint(condition=models.Q(duration_minutes__gt=0), name='study_item_duration_positive')),
        migrations.RemoveField('studyavailability', 'study_plan'),
        migrations.AlterField('studyavailability', 'student', models.ForeignKey(
            on_delete=django.db.models.deletion.CASCADE, related_name='study_availability', to='academic.student')),
        migrations.RenameField('studyavailability', 'availability_id', 'study_availability_id'),
        migrations.RemoveField('studyplan', 'status'),
        migrations.RemoveField('studyplan', 'created_at'),
        migrations.AlterField('studyplan', 'title', models.CharField(max_length=120)),
        migrations.AddConstraint('studyplan', models.UniqueConstraint(fields=['student', 'academic_period'], name='one_study_plan_per_period')),
        migrations.CreateModel(name='WorkloadRecord', fields=[
            ('workload_record_id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ('total_credits', models.SmallIntegerField()), ('findings', models.JSONField()),
            ('created_at', models.DateTimeField(auto_now_add=True)),
            ('academic_period', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='workload_records', to='academic.academicperiod')),
            ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='workload_records', to='academic.student')),
        ]),
        migrations.CreateModel(name='AdviceRecord', fields=[
            ('advice_record_id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ('topic', models.CharField(max_length=40)), ('advice_text', models.TextField()), ('rule_basis', models.TextField()),
            ('uses_external_factor', models.BooleanField(default=False)), ('created_at', models.DateTimeField(auto_now_add=True)),
            ('prediction_result', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='advice_records', to='predictions.predictionresult')),
            ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='advice_records', to='academic.student')),
            ('student_course', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='advice_records', to='academic.studentcourse')),
        ], options={'ordering': ['-created_at']}),
        migrations.AddConstraint('advicerecord', models.CheckConstraint(
            condition=models.Q(topic__in=['course_risk', 'course_choice', 'repeated_course', 'workload']), name='advice_topic_valid')),
    ]

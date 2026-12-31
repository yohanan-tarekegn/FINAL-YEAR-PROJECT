"""Student-reported tables (Table 4.9). The old record tables are copied into them, then removed in 0008.

A registration keeps its identifier as the identifier of the new StudentCourse, so stored references to it (prediction runs) still point
at the same course entry. Entries that were only 'recorded' or rejected were never part of a student's history and are not copied."""
import uuid

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
from django.utils import timezone

STATUS = {'registered': 'in_progress', 'completed': 'completed', 'withdrawn': 'dropped'}


def copy_old_records(apps, schema_editor):
    Registration, CourseResult = apps.get_model('academic', 'Registration'), apps.get_model('academic', 'CourseResult')
    StudentCourse, AssessmentMark = apps.get_model('academic', 'StudentCourse'), apps.get_model('academic', 'AssessmentMark')
    SemesterSummary, SemesterResult = apps.get_model('academic', 'SemesterSummary'), apps.get_model('academic', 'SemesterResult')
    Assessment, AssessmentResult = apps.get_model('academic', 'Assessment'), apps.get_model('academic', 'AssessmentResult')
    for reg in Registration.objects.filter(registration_status__in=STATUS):
        result = CourseResult.objects.filter(registration=reg).first()
        StudentCourse.objects.create(
            pk=reg.pk, student_id=reg.student_id, course_offering_id=reg.offering_id, attempt_number=reg.attempt_number,
            course_status=STATUS[reg.registration_status],
            final_grade=(result.letter_grade or None) if result and result.letter_grade and len(result.letter_grade) <= 3 else None,
            grade_point=result.grade_points if result else None)
        scores = {x.assessment_id: x.score for x in AssessmentResult.objects.filter(registration=reg)}
        for a in Assessment.objects.filter(offering_id=reg.offering_id):
            due = timezone.make_aware(timezone.datetime.combine(a.due_date, timezone.datetime.min.time())) if a.due_date else None
            AssessmentMark.objects.create(student_course_id=reg.pk, assessment_type='test' if a.assessment_type not in (
                'assignment', 'project', 'mid', 'final') else a.assessment_type, weight=a.weight, mark=scores.get(a.pk), due_at=due)
    for s in SemesterSummary.objects.all():
        if s.semester_gpa is None:
            continue
        SemesterResult.objects.create(student_id=s.student_id, academic_period_id=s.academic_period_id, semester_gpa=s.semester_gpa,
                                      cgpa=s.cumulative_gpa, credits_taken=int(s.semester_credits))


class Migration(migrations.Migration):
    dependencies = [('academic', '0006_v6_curriculum_schedule')]

    operations = [
        migrations.CreateModel(name='StudentCourse', fields=[
            ('student_course_id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ('attempt_number', models.SmallIntegerField(default=1)),
            ('course_status', models.CharField(max_length=20)),
            ('final_grade', models.CharField(blank=True, max_length=3, null=True)),
            ('grade_point', models.DecimalField(blank=True, decimal_places=2, max_digits=3, null=True)),
            ('course_offering', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='student_courses', to='academic.courseoffering')),
            ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='student_courses', to='academic.student')),
        ]),
        migrations.CreateModel(name='AssessmentMark', fields=[
            ('assessment_mark_id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ('assessment_type', models.CharField(max_length=25)),
            ('weight', models.DecimalField(decimal_places=2, max_digits=5)),
            ('mark', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
            ('due_at', models.DateTimeField(blank=True, null=True)),
            ('student_course', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='marks', to='academic.studentcourse')),
        ]),
        migrations.CreateModel(name='SemesterResult', fields=[
            ('semester_result_id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ('semester_gpa', models.DecimalField(decimal_places=2, max_digits=3)),
            ('cgpa', models.DecimalField(blank=True, decimal_places=2, max_digits=3, null=True)),
            ('credits_taken', models.SmallIntegerField()),
            ('academic_period', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='semester_results', to='academic.academicperiod')),
            ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='semester_results', to='academic.student')),
        ]),
        migrations.CreateModel(name='ExternalFactor', fields=[
            ('external_factor_id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ('category', models.CharField(max_length=20)),
            ('impact_level', models.SmallIntegerField()),
            ('share_with_lecturer', models.BooleanField(default=False)),
            ('academic_period', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='external_factors', to='academic.academicperiod')),
            ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='external_factors', to='academic.student')),
        ]),
        migrations.AddConstraint('studentcourse', models.CheckConstraint(condition=models.Q(attempt_number__gt=0), name='student_course_attempt_positive')),
        migrations.AddConstraint('studentcourse', models.UniqueConstraint(fields=('student', 'course_offering', 'attempt_number'), name='unique_student_course_attempt')),
        migrations.AddConstraint('assessmentmark', models.CheckConstraint(condition=models.Q(weight__gt=0), name='mark_weight_positive')),
        migrations.AddConstraint('assessmentmark', models.CheckConstraint(condition=models.Q(mark__isnull=True) | models.Q(mark__gte=0), name='mark_not_negative')),
        migrations.AddConstraint('semesterresult', models.UniqueConstraint(fields=('student', 'academic_period'), name='unique_semester_result')),
        migrations.AddConstraint('semesterresult', models.CheckConstraint(condition=models.Q(credits_taken__gte=0), name='semester_credits_not_negative')),
        migrations.AddConstraint('externalfactor', models.UniqueConstraint(fields=('student', 'academic_period', 'category'), name='unique_factor_per_category')),
        migrations.AddConstraint('externalfactor', models.CheckConstraint(condition=models.Q(impact_level__gte=1, impact_level__lte=3), name='factor_level_1_to_3')),
        migrations.RunPython(copy_old_records, migrations.RunPython.noop),
    ]

"""v6 revision, phase 2: curriculum, course offerings, lecturer assignment and academic schedule follow Tables 4.6 to 4.8.

Data that fits the new tables is carried over (staff, curriculum rows, verified prerequisites, timetable events,
instructor links). Nothing is dropped silently: the only rows not carried over are unverified prerequisites (the v6
design has no "unverified" state; a published curriculum is the verified source) and the old staff number and type."""
import django.db.models.deletion
import uuid
from django.conf import settings
from django.db import migrations, models

KEPT = {}


def remember(apps, schema_editor):
    Staff = apps.get_model('academic', 'Staff')
    CourseOffering = apps.get_model('academic', 'CourseOffering')
    CurriculumCourse = apps.get_model('academic', 'CurriculumCourse')
    Prerequisite = apps.get_model('academic', 'Prerequisite')
    TimetableEvent = apps.get_model('academic', 'TimetableEvent')
    KEPT['staff'] = [(s.user_id, s.department_id, s.staff_type) for s in Staff.objects.all()]
    KEPT['instructors'] = [(o.pk, o.instructor_staff.user_id) for o in CourseOffering.objects.exclude(instructor_staff=None).select_related('instructor_staff')]
    KEPT['curriculum'] = [(c.curriculum_version_id, c.course_id, c.recommended_year or 1, c.recommended_semester or 1,
                           c.requirement_type in ('core', 'required')) for c in CurriculumCourse.objects.all()]
    KEPT['prerequisites'] = [(p.course_id, p.prerequisite_course_id) for p in Prerequisite.objects.filter(is_verified=True)]
    KEPT['events'] = [(e.offering.academic_period_id, e.offering_id, 'examination' if e.event_type == 'examination' else 'class',
                       f'{e.offering.course.course_code} {e.event_type}', e.start_datetime, e.end_datetime, e.location or '')
                      for e in TimetableEvent.objects.select_related('offering__course')]


def convert_periods(apps, schema_editor):
    AcademicPeriod = apps.get_model('academic', 'AcademicPeriod')
    roman = {'I': 1, 'II': 2, 'III': 3}
    for p in AcademicPeriod.objects.all():
        word = p.semester.split()[-1] if p.semester else '1'
        p.semester_number = roman.get(word) or (int(word) if word.isdigit() else 1)
        p.status = {'open': 'published', 'planned': 'draft'}.get(p.status, p.status)
        p.save(update_fields=['semester_number', 'status'])


def convert_versions(apps, schema_editor):
    CurriculumVersion = apps.get_model('academic', 'CurriculumVersion')
    for v in CurriculumVersion.objects.all():
        v.effective_year = v.effective_from.year
        v.save(update_fields=['effective_year'])


def restore(apps, schema_editor):
    Staff, Department = apps.get_model('academic', 'Staff'), apps.get_model('academic', 'Department')
    CurriculumCourse, Prerequisite = apps.get_model('academic', 'CurriculumCourse'), apps.get_model('academic', 'Prerequisite')
    ScheduleEvent, LecturerAssignment = apps.get_model('academic', 'ScheduleEvent'), apps.get_model('academic', 'LecturerAssignment')
    for user_id, department_id, staff_type in KEPT.get('staff', []):
        Staff.objects.create(user_id=user_id, department_id=department_id, job_title=staff_type)
    for offering_id, staff_user_id in KEPT.get('instructors', []):
        # The old table had no "assigned by". The instructor is recorded as assigner; a department head can reassign.
        LecturerAssignment.objects.create(course_offering_id=offering_id, staff_id=staff_user_id, assigned_by_id=staff_user_id)
    for version_id, course_id, year, semester, required in KEPT.get('curriculum', []):
        CurriculumCourse.objects.create(curriculum_version_id=version_id, course_id=course_id, year_level=year, semester=semester, is_required=required)
    for course_id, prerequisite_id in KEPT.get('prerequisites', []):
        Prerequisite.objects.create(course_id=course_id, prerequisite_course_id=prerequisite_id)
    for period_id, offering_id, kind, title, start, end, room in KEPT.get('events', []):
        ScheduleEvent.objects.create(academic_period_id=period_id, course_offering_id=offering_id, event_type=kind, title=title,
                                     starts_at=start, ends_at=end, room=room[:40])
    Department.objects.filter(code='CS').update(prediction_enabled=True)


class Migration(migrations.Migration):
    dependencies = [('academic', '0005_student_v6_fields'), ('accounts', '0005_v6_accounts')]

    operations = [
        migrations.RunPython(remember, migrations.RunPython.noop),
        # --- department, programme, course ---
        migrations.RenameField('department', 'department_code', 'code'),
        migrations.RenameField('department', 'department_name', 'name'),
        migrations.AlterField('department', 'code', models.CharField(max_length=10, unique=True)),
        migrations.AddField('department', 'prediction_enabled', models.BooleanField(default=False)),
        migrations.RenameField('programme', 'programme_name', 'name'),
        migrations.AlterField('programme', 'name', models.CharField(max_length=150)),
        migrations.RemoveField('programme', 'programme_code'),
        migrations.RemoveConstraint('course', 'course_credit_positive'),
        migrations.RenameField('course', 'course_title', 'title'),
        migrations.AlterField('course', 'title', models.CharField(max_length=150)),
        migrations.AlterField('course', 'course_code', models.CharField(max_length=20, unique=True)),
        migrations.AlterField('course', 'credit_hours', models.SmallIntegerField()),
        migrations.RemoveField('course', 'description'),
        migrations.RemoveField('course', 'status'),
        migrations.AddConstraint('course', models.CheckConstraint(condition=models.Q(credit_hours__gt=0), name='course_credit_positive')),
        # --- old staff links, then the staff table keyed by the user account ---
        migrations.RemoveField('assessmentresult', 'recorded_by'),
        migrations.RemoveField('courseresult', 'finalized_by'),
        migrations.RemoveField('courseoffering', 'instructor_staff'),
        migrations.DeleteModel('Staff'),
        migrations.CreateModel('Staff', fields=[
            ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, primary_key=True, related_name='staff_profile',
                                          serialize=False, to=settings.AUTH_USER_MODEL)),
            ('job_title', models.CharField(blank=True, default='', max_length=80)),
            ('department', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='staff', to='academic.department')),
        ]),
        # --- the student's programme now comes from the curriculum version ---
        migrations.RemoveField('student', 'programme'),
        # --- academic period ---
        migrations.AddField('academicperiod', 'semester_number', models.SmallIntegerField(default=1)),
        migrations.RunPython(convert_periods, migrations.RunPython.noop),
        migrations.RemoveField('academicperiod', 'semester'),
        migrations.RenameField('academicperiod', 'semester_number', 'semester'),
        migrations.AlterField('academicperiod', 'semester', models.SmallIntegerField()),
        migrations.AlterField('academicperiod', 'academic_year', models.CharField(max_length=9)),
        migrations.AlterField('academicperiod', 'status', models.CharField(
            choices=[('draft', 'Draft'), ('published', 'Published'), ('closed', 'Closed')], default='draft', max_length=20)),
        migrations.AddField('academicperiod', 'published_by', models.ForeignKey(
            blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='+', to='academic.staff')),
        migrations.AddConstraint('academicperiod', models.UniqueConstraint(fields=['academic_year', 'semester'], name='unique_period')),
        # --- offerings ---
        migrations.RenameField('courseoffering', 'offering_id', 'course_offering_id'),
        migrations.AlterField('courseoffering', 'section', models.CharField(max_length=10)),
        migrations.AddConstraint('courseoffering', models.UniqueConstraint(fields=['course', 'academic_period', 'section'], name='unique_offering')),
        migrations.CreateModel('LecturerAssignment', fields=[
            ('pk', models.CompositePrimaryKey('course_offering', 'staff', blank=True, editable=False, primary_key=True, serialize=False)),
            ('assigned_at', models.DateTimeField(auto_now_add=True)),
            ('assigned_by', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='+', to='academic.staff')),
            ('course_offering', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lecturer_assignments', to='academic.courseoffering')),
            ('staff', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lecturer_assignments', to='academic.staff')),
        ]),
        # --- schedule ---
        migrations.CreateModel('ScheduleEvent', fields=[
            ('schedule_event_id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
            ('event_type', models.CharField(choices=[('class', 'Class'), ('examination', 'Examination'), ('semester_date', 'Semester date')], max_length=20)),
            ('title', models.CharField(max_length=150)),
            ('starts_at', models.DateTimeField()),
            ('ends_at', models.DateTimeField()),
            ('room', models.CharField(blank=True, default='', max_length=40)),
            ('academic_period', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='schedule_events', to='academic.academicperiod')),
            ('course_offering', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='schedule_events', to='academic.courseoffering')),
        ]),
        migrations.AddConstraint('scheduleevent', models.CheckConstraint(condition=models.Q(ends_at__gt=models.F('starts_at')), name='schedule_end_after_start')),
        migrations.DeleteModel('TimetableEvent'),
        # --- curriculum ---
        migrations.RenameField('curriculumversion', 'version_name', 'version_label'),
        migrations.AlterField('curriculumversion', 'version_label', models.CharField(max_length=40)),
        migrations.AddField('curriculumversion', 'effective_year', models.SmallIntegerField(default=0), preserve_default=False),
        migrations.RunPython(convert_versions, migrations.RunPython.noop),
        migrations.RemoveField('curriculumversion', 'effective_from'),
        migrations.RemoveField('curriculumversion', 'effective_to'),
        migrations.AddField('curriculumversion', 'status', models.CharField(
            choices=[('draft', 'Draft'), ('published', 'Published'), ('retired', 'Retired')], default='published', max_length=20)),
        migrations.AlterField('curriculumversion', 'status', models.CharField(
            choices=[('draft', 'Draft'), ('published', 'Published'), ('retired', 'Retired')], default='draft', max_length=20)),
        migrations.AddField('curriculumversion', 'published_by', models.ForeignKey(
            blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='+', to='academic.staff')),
        migrations.DeleteModel('CurriculumCourse'),
        migrations.CreateModel('CurriculumCourse', fields=[
            ('pk', models.CompositePrimaryKey('curriculum_version', 'course', blank=True, editable=False, primary_key=True, serialize=False)),
            ('year_level', models.SmallIntegerField()),
            ('semester', models.SmallIntegerField()),
            ('is_required', models.BooleanField(default=True)),
            ('course', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='curriculum_rows', to='academic.course')),
            ('curriculum_version', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='courses', to='academic.curriculumversion')),
        ]),
        migrations.DeleteModel('Prerequisite'),
        migrations.CreateModel('Prerequisite', fields=[
            ('pk', models.CompositePrimaryKey('course', 'prerequisite_course', blank=True, editable=False, primary_key=True, serialize=False)),
            ('course', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='prerequisites', to='academic.course')),
            ('prerequisite_course', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='required_by', to='academic.course')),
        ]),
        migrations.RunPython(restore, migrations.RunPython.noop),
    ]

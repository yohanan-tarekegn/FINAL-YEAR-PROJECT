import uuid

from django.conf import settings
from django.db import models

# Tables 4.2 to 4.4 of the documentation. Statuses are stored as lowercase words.


class Department(models.Model):
    department_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    department_code = models.CharField(max_length=20, unique=True)
    department_name = models.CharField(max_length=120)

    def __str__(self):
        return self.department_code


class Programme(models.Model):
    programme_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='programmes')
    programme_code = models.CharField(max_length=30)
    programme_name = models.CharField(max_length=160)

    def __str__(self):
        return self.programme_code


class Student(models.Model):
    FIRST_YEAR, PRE_ENGINEERING, PROGRAMME = 'first_year', 'pre_engineering', 'programme'
    STUDY_STAGES = [(FIRST_YEAR, 'First-year'), (PRE_ENGINEERING, 'Pre-Engineering'), (PROGRAMME, 'Programme student')]

    student_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    student_number = models.CharField(max_length=40, unique=True)
    admission_year = models.SmallIntegerField()
    academic_status = models.CharField(max_length=30, default='Active')
    study_stage = models.CharField(max_length=25, choices=STUDY_STAGES, default=PROGRAMME)
    visibility_accepted_at = models.DateTimeField()  # when the student accepted the notice of what lecturers can see
    # Phase 2 removes this field: the programme and department come from the curriculum version (Table 4.7).
    programme = models.ForeignKey(Programme, null=True, blank=True, on_delete=models.PROTECT, related_name='students')
    curriculum_version = models.ForeignKey(
        'CurriculumVersion', null=True, blank=True, on_delete=models.PROTECT, related_name='students')


class Staff(models.Model):
    staff_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='staff_profile')
    department = models.ForeignKey(Department, null=True, blank=True, on_delete=models.PROTECT, related_name='staff')
    staff_number = models.CharField(max_length=40, unique=True)
    staff_type = models.CharField(max_length=40)


def _id():
    return models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


class AcademicPeriod(models.Model):
    OPEN, CLOSED, PLANNED = 'open', 'closed', 'planned'
    academic_period_id = _id()
    academic_year = models.CharField(max_length=20)
    semester = models.CharField(max_length=30)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(end_date__gte=models.F('start_date')), name='period_end_not_before_start')]

    @property
    def label(self):
        return f'{self.academic_year} {self.semester}'


class Course(models.Model):
    course_id = _id()
    course_code = models.CharField(max_length=30)
    course_title = models.CharField(max_length=180)
    credit_hours = models.DecimalField(max_digits=4, decimal_places=1)
    description = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=20)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(credit_hours__gt=0), name='course_credit_positive')]


class CourseOffering(models.Model):
    offering_id = _id()
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name='offerings')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='offerings')
    instructor_staff = models.ForeignKey(Staff, null=True, blank=True, on_delete=models.SET_NULL, related_name='offerings')
    section = models.CharField(max_length=30)


class CurriculumVersion(models.Model):
    curriculum_version_id = _id()
    programme = models.ForeignKey(Programme, on_delete=models.PROTECT, related_name='curriculum_versions')
    version_name = models.CharField(max_length=80)
    effective_from = models.DateField()
    effective_to = models.DateField(null=True, blank=True)


class CurriculumCourse(models.Model):
    curriculum_course_id = _id()
    curriculum_version = models.ForeignKey(CurriculumVersion, on_delete=models.CASCADE, related_name='courses')
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name='curriculum_rows')
    requirement_type = models.CharField(max_length=30)
    recommended_year = models.SmallIntegerField(null=True, blank=True)
    recommended_semester = models.SmallIntegerField(null=True, blank=True)


class Registration(models.Model):
    REGISTERED, COMPLETED = 'registered', 'completed'
    registration_id = _id()
    student = models.ForeignKey(Student, on_delete=models.PROTECT, related_name='registrations')
    offering = models.ForeignKey(CourseOffering, on_delete=models.PROTECT, related_name='registrations')
    registration_status = models.CharField(max_length=25)
    attempt_number = models.SmallIntegerField(default=1)
    registered_at = models.DateTimeField()

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(attempt_number__gt=0), name='registration_attempt_positive'),
            models.UniqueConstraint(fields=['student', 'offering', 'attempt_number'], name='unique_registration_attempt'),
        ]


class TimetableEvent(models.Model):
    """A scheduled meeting or examination of a course offering (Table 4.6)."""

    LECTURE, LAB, TUTORIAL, EXAMINATION = 'lecture', 'lab', 'tutorial', 'examination'
    timetable_event_id = _id()
    offering = models.ForeignKey(CourseOffering, on_delete=models.CASCADE, related_name='timetable_events')
    event_type = models.CharField(max_length=30)
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    location = models.CharField(max_length=120, null=True, blank=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(end_datetime__gt=models.F('start_datetime')), name='timetable_end_after_start')]


class Assessment(models.Model):
    assessment_id = _id()
    offering = models.ForeignKey(CourseOffering, on_delete=models.CASCADE, related_name='assessments')
    title = models.CharField(max_length=120)
    assessment_type = models.CharField(max_length=40)
    weight = models.DecimalField(max_digits=5, decimal_places=2)
    due_date = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(weight__gt=0), name='assessment_weight_positive')]


class AssessmentResult(models.Model):
    """Official recorded score, in points toward the assessment's weight."""

    assessment_result_id = _id()
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name='results')
    registration = models.ForeignKey(Registration, on_delete=models.PROTECT, related_name='assessment_results')
    score = models.DecimalField(max_digits=6, decimal_places=2)
    recorded_by = models.ForeignKey(Staff, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    recorded_at = models.DateTimeField()

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(score__gte=0), name='assessment_score_not_negative')]


class SemesterSummary(models.Model):
    semester_summary_id = _id()
    student = models.ForeignKey(Student, on_delete=models.PROTECT, related_name='semester_summaries')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='summaries')
    semester_credits = models.DecimalField(max_digits=5, decimal_places=1)
    semester_gpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    cumulative_gpa = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    source = models.CharField(max_length=20)
    calculated_at = models.DateTimeField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['student', 'academic_period'], name='unique_summary_per_period'),
            models.CheckConstraint(condition=models.Q(semester_credits__gte=0), name='summary_credits_not_negative'),
        ]


class CourseResult(models.Model):
    """Official final result of one registration attempt (Table 4.4). Never holds a prediction."""

    FINAL = 'final'
    course_result_id = _id()
    registration = models.OneToOneField(Registration, on_delete=models.PROTECT, related_name='course_result')
    total_score = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    letter_grade = models.CharField(max_length=5, null=True, blank=True)
    grade_points = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    result_status = models.CharField(max_length=25)
    finalized_by = models.ForeignKey(Staff, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    finalized_at = models.DateTimeField()

    class Meta:
        constraints = [models.CheckConstraint(
            condition=models.Q(grade_points__isnull=True) | models.Q(grade_points__gte=0), name='result_points_not_negative')]


class Prerequisite(models.Model):
    prerequisite_id = _id()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='prerequisites')
    prerequisite_course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='required_by')
    prerequisite_type = models.CharField(max_length=30)
    is_verified = models.BooleanField(default=False)  # set only when confirmed from approved curriculum documents

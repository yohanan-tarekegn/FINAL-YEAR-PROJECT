import uuid

from django.conf import settings
from django.db import models

# Tables 4.2 to 4.4 of the documentation. Statuses are stored as lowercase words.


class Department(models.Model):
    """Table 4.7: Department. prediction_enabled follows Table 3.2 (prediction and study planning are CS-only for now)."""

    department_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=120)
    prediction_enabled = models.BooleanField(default=False)

    def __str__(self):
        return self.code

    # Legacy names still read by the old student pages; removed when those pages are rebuilt (phases 3 and 5).
    department_code = property(lambda self: self.code)
    department_name = property(lambda self: self.name)


class Programme(models.Model):
    programme_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name='programmes')
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name

    programme_name = property(lambda self: self.name)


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
    curriculum_version = models.ForeignKey(
        'CurriculumVersion', null=True, blank=True, on_delete=models.PROTECT, related_name='students')

    @property
    def programme(self):
        """Programme and department come from the curriculum version (Table 4.6); empty until one is known."""
        return self.curriculum_version.programme if self.curriculum_version_id else None

    @property
    def department(self):
        programme = self.programme
        return programme.department if programme else None


class Staff(models.Model):
    """Table 4.6: Staff. The primary key is the user account. A registrar has no department."""

    user = models.OneToOneField(settings.AUTH_USER_MODEL, primary_key=True, on_delete=models.CASCADE, related_name='staff_profile')
    department = models.ForeignKey(Department, null=True, blank=True, on_delete=models.PROTECT, related_name='staff')
    job_title = models.CharField(max_length=80, blank=True, default='')


def _id():
    return models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


class AcademicPeriod(models.Model):
    """Table 4.8: AcademicPeriod. A period is a draft until the registrar publishes it; students see published periods only."""

    DRAFT, PUBLISHED, CLOSED = 'draft', 'published', 'closed'
    STATUSES = [(DRAFT, 'Draft'), (PUBLISHED, 'Published'), (CLOSED, 'Closed')]
    OPEN, PLANNED = PUBLISHED, DRAFT  # legacy names used by the old student pages
    academic_period_id = _id()
    published_by = models.ForeignKey(Staff, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    academic_year = models.CharField(max_length=9)
    semester = models.SmallIntegerField()
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUSES, default=DRAFT)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(end_date__gte=models.F('start_date')), name='period_end_not_before_start'),
            models.UniqueConstraint(fields=['academic_year', 'semester'], name='unique_period'),
        ]

    @property
    def label(self):
        return f'{self.academic_year} Semester {self.semester}'


class Course(models.Model):
    course_id = _id()
    course_code = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=150)
    credit_hours = models.SmallIntegerField()

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(credit_hours__gt=0), name='course_credit_positive')]

    course_title = property(lambda self: self.title)

    def __str__(self):
        return self.course_code


class CourseOffering(models.Model):
    course_offering_id = _id()
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name='offerings')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='offerings')
    section = models.CharField(max_length=10)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['course', 'academic_period', 'section'], name='unique_offering')]

    offering_id = property(lambda self: self.course_offering_id)


class LecturerAssignment(models.Model):
    """Table 4.8: a department head links a lecturer to an offering. A lecturer sees students only through this link."""

    pk = models.CompositePrimaryKey('course_offering', 'staff')
    course_offering = models.ForeignKey(CourseOffering, on_delete=models.CASCADE, related_name='lecturer_assignments')
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name='lecturer_assignments')
    assigned_by = models.ForeignKey(Staff, on_delete=models.PROTECT, related_name='+')
    assigned_at = models.DateTimeField(auto_now_add=True)


class ScheduleEvent(models.Model):
    """Table 4.8: a class session, an examination or a semester date, published by the registrar."""

    CLASS, EXAMINATION, SEMESTER_DATE = 'class', 'examination', 'semester_date'
    TYPES = [(CLASS, 'Class'), (EXAMINATION, 'Examination'), (SEMESTER_DATE, 'Semester date')]
    schedule_event_id = _id()
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.CASCADE, related_name='schedule_events')
    course_offering = models.ForeignKey(CourseOffering, null=True, blank=True, on_delete=models.CASCADE, related_name='schedule_events')
    event_type = models.CharField(max_length=20, choices=TYPES)
    title = models.CharField(max_length=150)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    room = models.CharField(max_length=40, blank=True, default='')

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(ends_at__gt=models.F('starts_at')), name='schedule_end_after_start')]


class CurriculumVersion(models.Model):
    DRAFT, PUBLISHED, RETIRED = 'draft', 'published', 'retired'
    STATUSES = [(DRAFT, 'Draft'), (PUBLISHED, 'Published'), (RETIRED, 'Retired')]
    curriculum_version_id = _id()
    programme = models.ForeignKey(Programme, on_delete=models.PROTECT, related_name='curriculum_versions')
    published_by = models.ForeignKey(Staff, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    version_label = models.CharField(max_length=40)
    effective_year = models.SmallIntegerField()  # first admission year it applies to
    status = models.CharField(max_length=20, choices=STATUSES, default=DRAFT)

    version_name = property(lambda self: self.version_label)


class CurriculumCourse(models.Model):
    pk = models.CompositePrimaryKey('curriculum_version', 'course')
    curriculum_version = models.ForeignKey(CurriculumVersion, on_delete=models.CASCADE, related_name='courses')
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name='curriculum_rows')
    year_level = models.SmallIntegerField()
    semester = models.SmallIntegerField()
    is_required = models.BooleanField(default=True)

    recommended_year = property(lambda self: self.year_level)
    recommended_semester = property(lambda self: self.semester)
    requirement_type = property(lambda self: 'core' if self.is_required else 'elective')


class Prerequisite(models.Model):
    """Table 4.7: `course` cannot be taken before `prerequisite_course` is passed. Cycles are refused when a curriculum is saved."""

    pk = models.CompositePrimaryKey('course', 'prerequisite_course')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='prerequisites')
    prerequisite_course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='required_by')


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
    finalized_at = models.DateTimeField()

    class Meta:
        constraints = [models.CheckConstraint(
            condition=models.Q(grade_points__isnull=True) | models.Q(grade_points__gte=0), name='result_points_not_negative')]

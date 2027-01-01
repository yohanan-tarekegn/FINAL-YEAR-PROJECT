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
    # Last day to add or drop a course. Empty until the registrar enters it; workload advice then gives no course change.
    add_drop_deadline = models.DateField(null=True, blank=True)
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
    """Table 4.8: the link between a lecturer and an offering. Publishing the class timetable creates it; nobody assigns it by hand.
    A lecturer sees students only through this link."""

    pk = models.CompositePrimaryKey('course_offering', 'staff')
    course_offering = models.ForeignKey(CourseOffering, on_delete=models.CASCADE, related_name='lecturer_assignments')
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, related_name='lecturer_assignments')
    linked_at = models.DateTimeField(auto_now_add=True)  # when the published timetable created the link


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
    # Class rows only: the lecturer of the section, kept until the timetable is published, when the link is created (decided with the project owner).
    lecturer_email = models.EmailField(blank=True, default='')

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
    # Easy, medium or hard, set by the department head. Empty until set; nothing is guessed.
    difficulty_label = models.CharField(max_length=10, blank=True, default='')

    recommended_year = property(lambda self: self.year_level)
    recommended_semester = property(lambda self: self.semester)
    requirement_type = property(lambda self: 'core' if self.is_required else 'elective')


class Prerequisite(models.Model):
    """Table 4.7: `course` cannot be taken before `prerequisite_course` is passed. Cycles are refused when a curriculum is saved."""

    pk = models.CompositePrimaryKey('course', 'prerequisite_course')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='prerequisites')
    prerequisite_course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='required_by')


class StudentCourse(models.Model):
    """Table 4.9: a course entry made by the student. Everything in it is student-reported (FR-09, FR-16), never official."""

    PLANNED, IN_PROGRESS, COMPLETED, DROPPED = 'planned', 'in_progress', 'completed', 'dropped'
    # Ranges the student selects for each course (FR-12); the position in the list is the ordinal value used as a prediction input.
    STUDY_HOURS = ('0-2', '3-5', '6-10', 'over-10')
    ATTENDANCE = ('below-50', '50-74', '75-89', '90-up')
    STATUSES = (PLANNED, IN_PROGRESS, COMPLETED, DROPPED)
    student_course_id = _id()
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='student_courses')
    course_offering = models.ForeignKey(CourseOffering, on_delete=models.PROTECT, related_name='student_courses')
    attempt_number = models.SmallIntegerField(default=1)
    study_hours_range = models.CharField(max_length=10, blank=True, default='')  # 0-2, 3-5, 6-10 or more than 10 hours each week
    attendance_range = models.CharField(max_length=10, blank=True, default='')  # below 50, 50-74, 75-89 or 90 and above, in percent
    course_status = models.CharField(max_length=20)
    final_grade = models.CharField(max_length=3, null=True, blank=True)
    grade_point = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(attempt_number__gt=0), name='student_course_attempt_positive'),
            models.UniqueConstraint(fields=['student', 'course_offering', 'attempt_number'], name='unique_student_course_attempt'),
        ]


class AssessmentMark(models.Model):
    """Table 4.9: an assessment of a student's course, with the weight and mark as the student reports them."""

    TYPES = ('test', 'assignment', 'project', 'mid', 'final')
    assessment_mark_id = _id()
    student_course = models.ForeignKey(StudentCourse, on_delete=models.CASCADE, related_name='marks')
    assessment_type = models.CharField(max_length=25)
    weight = models.DecimalField(max_digits=5, decimal_places=2)
    mark = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    due_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(weight__gt=0), name='mark_weight_positive'),
            models.CheckConstraint(condition=models.Q(mark__isnull=True) | models.Q(mark__gte=0), name='mark_not_negative'),
        ]


class SemesterResult(models.Model):
    """Table 4.9: the semester GPA and CGPA that the student reports for a completed semester."""

    semester_result_id = _id()
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='semester_results')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='semester_results')
    semester_gpa = models.DecimalField(max_digits=3, decimal_places=2)
    cgpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    credits_taken = models.SmallIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['student', 'academic_period'], name='unique_semester_result'),
            models.CheckConstraint(condition=models.Q(credits_taken__gte=0), name='semester_credits_not_negative'),
        ]


class ExternalFactor(models.Model):
    """Table 4.14: one optional statement for a period: the ticked categories (ExternalFactorCategory) and ONE level from 0 to 3. No free text (NFR-17).
    Hidden from lecturers unless `share_with_lecturer` is true. Never written to logs, errors or notifications.
    Only the level goes to the prediction; the categories go to the advice component only."""

    CATEGORIES = ('illness', 'family', 'financial', 'work', 'housing', 'internet_power', 'other')
    external_factor_id = _id()
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='external_factors')
    academic_period = models.ForeignKey(AcademicPeriod, on_delete=models.PROTECT, related_name='external_factors')
    impact_level = models.SmallIntegerField()  # 0 none, 1 a little, 2 a lot, 3 very serious
    share_with_lecturer = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['student', 'academic_period'], name='unique_factor_per_period'),
            models.CheckConstraint(condition=models.Q(impact_level__gte=0, impact_level__lte=3), name='factor_level_0_to_3'),
        ]

    @property
    def category_list(self):
        return sorted(self.categories.values_list('category', flat=True))


class ExternalFactorCategory(models.Model):
    """Table 4.14: one row for each ticked category of an external factor statement."""

    pk = models.CompositePrimaryKey('external_factor', 'category')
    external_factor = models.ForeignKey(ExternalFactor, on_delete=models.CASCADE, related_name='categories')
    category = models.CharField(max_length=20)

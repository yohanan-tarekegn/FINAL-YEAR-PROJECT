from decimal import Decimal

from rest_framework import serializers

from accounts.models import Role
from .models import (AcademicPeriod, Course, CourseOffering, CurriculumCourse, CurriculumVersion, Department,
                     Prerequisite, Programme, Registration, Staff, TimetableEvent)


class Checked(serializers.ModelSerializer):
    """Helpers for validating partial updates against the stored record."""

    def current(self, attrs, name):
        return attrs[name] if name in attrs else getattr(self.instance, name, None)

    def changed(self, attrs, name):
        return self.instance is not None and name in attrs and attrs[name] != getattr(self.instance, name)

    def require_unique(self, model, message, **lookup):
        qs = model.objects.filter(**lookup)
        if self.instance is not None:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError(message)


class DepartmentSerializer(Checked):
    class Meta:
        model = Department
        fields = ['department_id', 'department_code', 'department_name']
        read_only_fields = ['department_id']

    def validate_department_code(self, value):
        self.require_unique(Department, 'That department code is already in use.', department_code__iexact=value)
        return value.upper()


class ProgrammeSerializer(Checked):
    department_code = serializers.CharField(source='department.department_code', read_only=True)

    class Meta:
        model = Programme
        fields = ['programme_id', 'department', 'department_code', 'programme_code', 'programme_name']
        read_only_fields = ['programme_id']

    def validate(self, attrs):
        if self.changed(attrs, 'department') and self.instance.students.exists():
            raise serializers.ValidationError('A programme with students cannot move to another department.')
        self.require_unique(Programme, 'That programme code is already used in this department.',
                            department=self.current(attrs, 'department'), programme_code=self.current(attrs, 'programme_code'))
        return attrs


class CourseSerializer(Checked):
    status = serializers.ChoiceField(['active', 'inactive'], default='active')
    credit_hours = serializers.DecimalField(max_digits=4, decimal_places=1, min_value=Decimal('0.1'))

    class Meta:
        model = Course
        fields = ['course_id', 'course_code', 'course_title', 'credit_hours', 'description', 'status']
        read_only_fields = ['course_id']

    def validate_course_code(self, value):
        self.require_unique(Course, 'That course code is already in use.', course_code__iexact=value)
        return value

    def validate(self, attrs):
        if self.instance is not None and (self.changed(attrs, 'credit_hours') or self.changed(attrs, 'course_code')):
            if Registration.objects.filter(offering__course=self.instance).exists():
                raise serializers.ValidationError(
                    'Credit hours and course code cannot change after students have registered. Deactivate this course and add a new one.')
        return attrs


class PeriodSerializer(Checked):
    status = serializers.ChoiceField(['planned', 'open', 'closed'])

    class Meta:
        model = AcademicPeriod
        fields = ['academic_period_id', 'academic_year', 'semester', 'start_date', 'end_date', 'status']
        read_only_fields = ['academic_period_id']

    def validate(self, attrs):
        if self.current(attrs, 'end_date') < self.current(attrs, 'start_date'):
            raise serializers.ValidationError('The end date cannot be before the start date.')
        self.require_unique(AcademicPeriod, 'That academic year and semester already exist.',
                            academic_year=self.current(attrs, 'academic_year'), semester=self.current(attrs, 'semester'))
        status = self.current(attrs, 'status')
        if self.instance is not None and self.instance.status == 'closed' and status != 'closed':
            raise serializers.ValidationError('A closed period cannot be reopened.')
        if status == 'open':
            self.require_unique(AcademicPeriod, 'Another period is already open. Close it first.', status='open')
        return attrs


class CurriculumVersionSerializer(Checked):
    programme_code = serializers.CharField(source='programme.programme_code', read_only=True)
    course_count = serializers.SerializerMethodField()
    student_count = serializers.SerializerMethodField()

    class Meta:
        model = CurriculumVersion
        fields = ['curriculum_version_id', 'programme', 'programme_code', 'version_name', 'effective_from', 'effective_to',
                  'course_count', 'student_count']
        read_only_fields = ['curriculum_version_id']

    def get_course_count(self, obj):  # the list view annotates these; a freshly saved row is counted directly
        return obj.course_count if hasattr(obj, 'course_count') else obj.courses.count()

    def get_student_count(self, obj):
        return obj.student_count if hasattr(obj, 'student_count') else obj.students.count()

    def validate(self, attrs):
        if self.changed(attrs, 'programme'):
            raise serializers.ValidationError('The programme of a curriculum version cannot change.')
        to = self.current(attrs, 'effective_to')
        if to and to < self.current(attrs, 'effective_from'):
            raise serializers.ValidationError('The end date cannot be before the start date.')
        self.require_unique(CurriculumVersion, 'That version name already exists for this programme.',
                            programme=self.current(attrs, 'programme'), version_name=self.current(attrs, 'version_name'))
        return attrs


def version_in_use(version):
    return version.students.exists()


class CurriculumCourseSerializer(Checked):
    course_code = serializers.CharField(source='course.course_code', read_only=True)
    course_title = serializers.CharField(source='course.course_title', read_only=True)
    credit_hours = serializers.DecimalField(source='course.credit_hours', max_digits=4, decimal_places=1, read_only=True)
    recommended_year = serializers.IntegerField(min_value=1, allow_null=True, required=False)
    recommended_semester = serializers.IntegerField(min_value=1, allow_null=True, required=False)

    class Meta:
        model = CurriculumCourse
        fields = ['curriculum_course_id', 'curriculum_version', 'course', 'course_code', 'course_title', 'credit_hours',
                  'requirement_type', 'recommended_year', 'recommended_semester']
        read_only_fields = ['curriculum_course_id']

    def validate(self, attrs):
        version = self.current(attrs, 'curriculum_version')
        if self.instance is not None and (self.changed(attrs, 'curriculum_version') or self.changed(attrs, 'course')):
            raise serializers.ValidationError('Remove the row and add it again to change its course or version.')
        if version_in_use(version):
            raise serializers.ValidationError('This curriculum version is assigned to students. Create a new version for changes.')
        if self.instance is None and attrs['course'].status != 'active':
            raise serializers.ValidationError('An inactive course cannot be added to a curriculum.')
        self.require_unique(CurriculumCourse, 'That course is already in this curriculum version.',
                            curriculum_version=version, course=self.current(attrs, 'course'))
        return attrs


def _reaches(start_id, target_id):
    """True when `target_id` can be reached from `start_id` by following prerequisite links."""
    seen, stack = set(), [start_id]
    while stack:
        node = stack.pop()
        if node == target_id:
            return True
        if node in seen:
            continue
        seen.add(node)
        stack.extend(Prerequisite.objects.filter(course_id=node).values_list('prerequisite_course_id', flat=True))
    return False


class PrerequisiteSerializer(Checked):
    course_code = serializers.CharField(source='course.course_code', read_only=True)
    prerequisite_course_code = serializers.CharField(source='prerequisite_course.course_code', read_only=True)

    class Meta:
        model = Prerequisite
        fields = ['prerequisite_id', 'course', 'course_code', 'prerequisite_course', 'prerequisite_course_code',
                  'prerequisite_type', 'is_verified']
        read_only_fields = ['prerequisite_id']

    def validate(self, attrs):
        course, required = self.current(attrs, 'course'), self.current(attrs, 'prerequisite_course')
        if self.instance is not None and (self.changed(attrs, 'course') or self.changed(attrs, 'prerequisite_course')):
            raise serializers.ValidationError('Remove the rule and add it again to change its courses.')
        if course == required:
            raise serializers.ValidationError('A course cannot be its own prerequisite.')
        if self.instance is None:
            self.require_unique(Prerequisite, 'That prerequisite already exists.', course=course, prerequisite_course=required)
            if _reaches(required.pk, course.pk):
                raise serializers.ValidationError('That would make the prerequisites circular.')
        return attrs


class OfferingSerializer(Checked):
    course_code = serializers.CharField(source='course.course_code', read_only=True)
    course_title = serializers.CharField(source='course.course_title', read_only=True)
    period_label = serializers.CharField(source='academic_period.label', read_only=True)
    instructor_name = serializers.SerializerMethodField()

    class Meta:
        model = CourseOffering
        fields = ['offering_id', 'course', 'course_code', 'course_title', 'academic_period', 'period_label',
                  'instructor_staff', 'instructor_name', 'section']
        read_only_fields = ['offering_id']

    def get_instructor_name(self, obj):
        return obj.instructor_staff.user.full_name if obj.instructor_staff else None

    def validate(self, attrs):
        if self.instance is not None and (self.changed(attrs, 'course') or self.changed(attrs, 'academic_period')):
            if self.instance.registrations.exists():
                raise serializers.ValidationError('An offering with registrations cannot change its course or period.')
        course, period = self.current(attrs, 'course'), self.current(attrs, 'academic_period')
        if self.instance is None:
            if course.status != 'active':
                raise serializers.ValidationError('An inactive course cannot be offered.')
            if period.status == 'closed':
                raise serializers.ValidationError('A closed period cannot get new offerings.')
        instructor = attrs.get('instructor_staff')
        if instructor is not None and instructor.user.role_name != Role.LECTURER:
            raise serializers.ValidationError('The instructor must be a lecturer.')
        self.require_unique(CourseOffering, 'That section is already offered in this period.',
                            course=course, academic_period=period, section=self.current(attrs, 'section'))
        return attrs


class TimetableEventSerializer(Checked):
    course_code = serializers.CharField(source='offering.course.course_code', read_only=True)
    period_label = serializers.CharField(source='offering.academic_period.label', read_only=True)
    section = serializers.CharField(source='offering.section', read_only=True)
    event_type = serializers.ChoiceField(['lecture', 'lab', 'tutorial', 'examination'])

    class Meta:
        model = TimetableEvent
        fields = ['timetable_event_id', 'offering', 'course_code', 'section', 'period_label', 'event_type',
                  'start_datetime', 'end_datetime', 'location']
        read_only_fields = ['timetable_event_id']

    def validate(self, attrs):
        start, end = self.current(attrs, 'start_datetime'), self.current(attrs, 'end_datetime')
        if end <= start:
            raise serializers.ValidationError('The event must end after it starts.')
        offering = self.current(attrs, 'offering')
        if offering.academic_period.status == 'closed':
            raise serializers.ValidationError('A closed period cannot get timetable changes.')
        return attrs

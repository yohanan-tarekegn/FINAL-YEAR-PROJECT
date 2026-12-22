from django.db.models import Count
from django.db.models.deletion import ProtectedError
from rest_framework import serializers, viewsets
from rest_framework.response import Response
from rest_framework.routers import SimpleRouter
from rest_framework.views import APIView

from accounts.models import AuditLog, Role
from accounts.notifications import notify
from accounts.permissions import role_required
from . import admin_serializers as s
from .models import (AcademicPeriod, Course, CourseOffering, CurriculumCourse, CurriculumVersion, Department,
                     Prerequisite, Programme, Staff, TimetableEvent)


class StructureViewSet(viewsets.ModelViewSet):
    """Administrator-only maintenance of the academic structure. Every change is written to the audit log."""
    permission_classes = [role_required(Role.ADMIN)]
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']
    resource = ''

    def audit(self, verb, obj, **context):
        AuditLog.record(f'structure_{self.resource}_{verb}', actor=self.request.user,
                        resource_type=type(obj).__name__, resource_id=obj.pk, **context)

    def perform_create(self, serializer):
        self.audit('created', serializer.save())

    def perform_update(self, serializer):
        instance = serializer.instance
        fields = sorted(k for k, v in serializer.validated_data.items() if getattr(instance, k) != v)
        obj = serializer.save()
        if fields:
            self.audit('updated', obj, fields=fields)

    def check_deletable(self, instance):
        """Override to add rules beyond the database's protection of records that have history."""

    def perform_destroy(self, instance):
        self.check_deletable(instance)
        pk, kind = instance.pk, type(instance).__name__
        try:
            instance.delete()
        except ProtectedError:
            raise serializers.ValidationError(
                'This record is used by other records, so it cannot be deleted. Deactivate or close it instead.')
        AuditLog.record(f'structure_{self.resource}_deleted', actor=self.request.user, resource_type=kind, resource_id=pk)


class DepartmentViewSet(StructureViewSet):
    resource, serializer_class = 'department', s.DepartmentSerializer
    queryset = Department.objects.order_by('department_code')


class ProgrammeViewSet(StructureViewSet):
    resource, serializer_class = 'programme', s.ProgrammeSerializer

    def get_queryset(self):
        qs = Programme.objects.select_related('department').order_by('department__department_code', 'programme_code')
        return qs.filter(department_id=self.request.query_params['department']) if 'department' in self.request.query_params else qs


class CourseViewSet(StructureViewSet):
    resource, serializer_class = 'course', s.CourseSerializer
    queryset = Course.objects.order_by('course_code')


class PeriodViewSet(StructureViewSet):
    resource, serializer_class = 'period', s.PeriodSerializer
    queryset = AcademicPeriod.objects.order_by('-start_date')


class CurriculumViewSet(StructureViewSet):
    resource, serializer_class = 'curriculum', s.CurriculumVersionSerializer

    def get_queryset(self):
        qs = (CurriculumVersion.objects.select_related('programme').order_by('programme__programme_code', '-effective_from')
              .annotate(course_count=Count('courses', distinct=True), student_count=Count('students', distinct=True)))
        return qs.filter(programme_id=self.request.query_params['programme']) if 'programme' in self.request.query_params else qs

    def check_deletable(self, instance):
        if instance.students.exists():
            raise serializers.ValidationError('This curriculum version is assigned to students. Set an end date instead.')


class CurriculumCourseViewSet(StructureViewSet):
    resource, serializer_class = 'curriculum-course', s.CurriculumCourseSerializer

    def get_queryset(self):
        qs = CurriculumCourse.objects.select_related('course', 'curriculum_version').order_by(
            'recommended_year', 'recommended_semester', 'course__course_code')
        p = self.request.query_params
        return qs.filter(curriculum_version_id=p['curriculum_version']) if 'curriculum_version' in p else qs

    def check_deletable(self, instance):
        if s.version_in_use(instance.curriculum_version):
            raise serializers.ValidationError('This curriculum version is assigned to students. Create a new version for changes.')


class PrerequisiteViewSet(StructureViewSet):
    resource, serializer_class = 'prerequisite', s.PrerequisiteSerializer
    queryset = Prerequisite.objects.select_related('course', 'prerequisite_course').order_by('course__course_code')


class OfferingViewSet(StructureViewSet):
    resource, serializer_class = 'offering', s.OfferingSerializer

    def _tell_instructor(self, offering, before=None):
        staff = offering.instructor_staff
        if staff and (before is None or before != staff.pk):
            notify(staff.user, 'Course assigned', f'You are now the instructor of {offering.course.course_code} section {offering.section} ({offering.academic_period.label}).', 'assignment')

    def perform_create(self, serializer):
        super().perform_create(serializer)
        self._tell_instructor(serializer.instance)

    def perform_update(self, serializer):
        before = serializer.instance.instructor_staff_id
        super().perform_update(serializer)
        self._tell_instructor(serializer.instance, before)

    def get_queryset(self):
        qs = (CourseOffering.objects.select_related('course', 'academic_period', 'instructor_staff__user')
              .order_by('-academic_period__start_date', 'course__course_code', 'section'))
        p = self.request.query_params
        return qs.filter(academic_period_id=p['academic_period']) if 'academic_period' in p else qs


class InstructorsView(APIView):
    """Lecturers who can be assigned to an offering."""
    permission_classes = [role_required(Role.ADMIN)]

    def get(self, request):
        staff = Staff.objects.filter(user__role_assignments__role__role_name=Role.LECTURER).select_related('user').order_by('user__full_name')
        return Response([{'staff_id': str(x.pk), 'full_name': x.user.full_name, 'staff_number': x.staff_number} for x in staff])


class TimetableViewSet(StructureViewSet):
    resource, serializer_class = 'timetable-event', s.TimetableEventSerializer

    def get_queryset(self):
        qs = TimetableEvent.objects.select_related('offering__course', 'offering__academic_period').order_by('start_datetime')
        p = self.request.query_params
        return qs.filter(offering_id=p['offering']) if 'offering' in p else qs


router = SimpleRouter()
for prefix, view in [('departments', DepartmentViewSet), ('programmes', ProgrammeViewSet), ('courses', CourseViewSet),
                     ('periods', PeriodViewSet), ('curricula', CurriculumViewSet),
                     ('curriculum-courses', CurriculumCourseViewSet), ('prerequisites', PrerequisiteViewSet),
                     ('offerings', OfferingViewSet), ('timetable-events', TimetableViewSet)]:
    router.register(prefix, view, basename=prefix)

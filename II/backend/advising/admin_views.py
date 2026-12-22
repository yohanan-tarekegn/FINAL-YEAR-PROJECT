"""Administrator maintenance of advisor assignments. Assignments are ended with an end date, never deleted."""
from datetime import date

from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.routers import SimpleRouter
from rest_framework.views import APIView

from academic.admin_views import StructureViewSet
from academic.admin_serializers import Checked
from academic.models import Staff, Student
from accounts.models import Role
from accounts.notifications import notify
from accounts.permissions import role_required
from .models import AdvisorAssignment


class AssignmentSerializer(Checked):
    student_number = serializers.CharField(source='student.student_number', read_only=True)
    student_name = serializers.CharField(source='student.user.full_name', read_only=True)
    advisor_name = serializers.CharField(source='advisor_staff.user.full_name', read_only=True)

    class Meta:
        model = AdvisorAssignment
        fields = ['advisor_assignment_id', 'student', 'student_number', 'student_name', 'advisor_staff', 'advisor_name',
                  'assigned_from', 'assigned_to']
        read_only_fields = ['advisor_assignment_id']

    def validate(self, attrs):
        if self.instance is not None and (self.changed(attrs, 'student') or self.changed(attrs, 'advisor_staff')):
            raise serializers.ValidationError('To change the student or advisor, end this assignment and add a new one.')
        student, advisor = self.current(attrs, 'student'), self.current(attrs, 'advisor_staff')
        start, end = self.current(attrs, 'assigned_from'), self.current(attrs, 'assigned_to')
        if end is not None and end < start:
            raise serializers.ValidationError('The end date cannot be before the start date.')
        if advisor.user.role_name != Role.ADVISOR:
            raise serializers.ValidationError('The advisor must be an academic advisor account.')
        if advisor.department_id != student.programme.department_id:
            raise serializers.ValidationError("The advisor must belong to the student's department.")
        others = AdvisorAssignment.objects.filter(student=student)
        if self.instance is not None:
            others = others.exclude(pk=self.instance.pk)
        for o in others:
            if (end is None or o.assigned_from <= end) and (o.assigned_to is None or o.assigned_to >= start):
                raise serializers.ValidationError('This student already has an advisor assignment in that period.')
        return attrs


class AssignmentViewSet(StructureViewSet):
    resource, serializer_class = 'advisor-assignment', AssignmentSerializer
    queryset = AdvisorAssignment.objects.select_related('student__user', 'advisor_staff__user').order_by('-assigned_from', 'student__student_number')

    def perform_create(self, serializer):
        a = serializer.save()
        notify(a.student.user, 'Advisor assigned', f'{a.advisor_staff.user.full_name} is now your academic advisor.', 'assignment')
        notify(a.advisor_staff.user, 'New advisee', f'{a.student.user.full_name} ({a.student.student_number}) was assigned to you.', 'assignment')
        self.audit('created', a)

    def check_deletable(self, instance):
        raise serializers.ValidationError('An assignment is kept as history. Set an end date to end it.')


class ChoicesView(APIView):
    permission_classes = [role_required(Role.ADMIN)]

    def get(self, request):
        advisors = Staff.objects.filter(user__role_assignments__role__role_name=Role.ADVISOR).select_related('user', 'department')
        students = Student.objects.select_related('user', 'programme__department').order_by('student_number')
        return Response({
            'advisors': [{'staff_id': str(a.pk), 'label': f"{a.user.full_name} ({a.department.department_code if a.department else '-'})"} for a in advisors],
            'students': [{'student_id': str(s.pk), 'label': f'{s.student_number}, {s.user.full_name} ({s.programme.department.department_code})'} for s in students]})


router = SimpleRouter()
router.register('', AssignmentViewSet, basename='advisor-assignments')

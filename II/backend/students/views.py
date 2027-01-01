from django.core.exceptions import ValidationError as DjangoValidationError
from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.views import APIView

from academic.models import Student
from accounts.models import Role
from accounts.permissions import role_required
from . import dashboard, records, workload


class DashboardView(APIView):
    """Only the logged-in student's own data: there is no student id in the URL."""
    permission_classes = [role_required(Role.STUDENT)]

    def get(self, request):
        student = Student.objects.select_related('curriculum_version__programme__department').filter(user=request.user).first()
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        return Response(dashboard.build(student))


class StudentOnlyView(APIView):
    """Base for the records pages: each returns only the logged-in student's own data."""
    permission_classes = [role_required(Role.STUDENT)]
    build = None

    def get(self, request):
        student = (Student.objects.select_related('user', 'curriculum_version__programme__department', 'curriculum_version')
                   .filter(user=request.user).first())
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        return Response(type(self).build(student))


class ProfileView(StudentOnlyView):
    build = staticmethod(records.profile)


class ProgressView(StudentOnlyView):
    build = staticmethod(records.progress)


class ProgressDownloadView(StudentOnlyView):
    """FR-54: the student's own progress summary as a CSV file."""

    def get(self, request):
        student = Student.objects.select_related('curriculum_version').filter(user=request.user).first()
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        res = HttpResponse(records.progress_csv(student), content_type='text/csv; charset=utf-8')
        res['Content-Disposition'] = 'attachment; filename="my-progress.csv"'
        return res


class WorkloadView(StudentOnlyView):
    """Own workload for one period (`?period=<id>`; the open period by default). POST stores the analysis (Table 4.11)."""

    def _student(self, request):
        return Student.objects.select_related('curriculum_version__programme__department').filter(user=request.user).first()

    def get(self, request):
        student = self._student(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        try:
            return Response(workload.build(student, request.query_params.get('period')))
        except (ValueError, DjangoValidationError):
            return Response({'detail': 'Choose a listed period.'}, status=400)

    def post(self, request):
        from django.core.serializers.json import DjangoJSONEncoder
        import json
        from planning.models import WorkloadRecord
        student = self._student(request)
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        try:
            data = workload.build(student, request.data.get('period'))
        except (ValueError, DjangoValidationError):
            return Response({'detail': 'Choose a listed period.'}, status=400)
        if data.get('period') is None:
            return Response({'detail': 'There is no academic period to analyse.'}, status=400)
        findings = {k: v for k, v in data.items() if k not in ('periods',)}
        record = WorkloadRecord.objects.create(
            student=student, academic_period_id=data['period']['id'], total_credits=round(data['credits']['total']),
            findings=json.loads(json.dumps(findings, cls=DjangoJSONEncoder)))
        load = data['course_load']
        record.busiest_week_items, record.load_level, record.rule_version = data['busiest_week_items'], load['load_level'], load['rule_version']
        record.save(update_fields=['busiest_week_items', 'load_level', 'rule_version'])
        from planning.models import CourseLoadSuggestion
        CourseLoadSuggestion.objects.bulk_create([CourseLoadSuggestion(workload_record=record, course_offering_id=x['offering_id'], action=x['action'],
                                                                      reason=x['reason']) for x in load['suggestions']])
        return Response({'saved': True, 'created_at': record.created_at}, status=201)


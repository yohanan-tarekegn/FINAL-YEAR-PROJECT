"""The student's own history of predictions, course advice and selection advice (FR-48, SUC-010). Read only; own records only."""
from academic.models import AcademicPeriod, Student
from accounts.models import Role
from accounts.permissions import role_required
from planning.advice_views import record_payload
from planning.models import AdviceRecord
from predictions.models import PredictionResult
from predictions.summary import result_payload
from rest_framework.response import Response

from accounts.paging import paginate
from rest_framework.views import APIView
from selection.models import SelectionRequest
from selection.views import request_data

TYPES = ('predictions', 'advice', 'selection')


class HistoryView(APIView):
    """`?type=predictions|advice|selection` and, optionally, `&period=<id>`."""
    permission_classes = [role_required(Role.STUDENT)]

    def get(self, request):
        student = Student.objects.filter(user=request.user).first()
        if student is None:
            return Response({'detail': 'No student profile is linked to this account.'}, status=404)
        kind = request.query_params.get('type', 'predictions')
        if kind not in TYPES:
            return Response({'detail': 'Choose predictions, advice or selection.'}, status=400)
        period = None
        if request.query_params.get('period'):
            try:
                period = AcademicPeriod.objects.filter(pk=request.query_params['period']).first()
            except Exception:
                period = None
            if period is None:
                return Response({'detail': 'Choose a listed semester.'}, status=400)
        if kind == 'predictions':
            rows = PredictionResult.objects.filter(prediction_request__student=student, prediction_request__request_status='completed')
            if period:
                rows = rows.filter(prediction_request__academic_period=period)
            rows = rows.select_related('prediction_request__model_version__prediction_model', 'prediction_request__academic_period',
                                       'prediction_request__student_course__course_offering__course').prefetch_related('indicators').order_by('-created_at')
            rows, paging = paginate(request, rows)
            items = [result_payload(r) for r in rows]
        elif kind == 'advice':
            rows = AdviceRecord.objects.filter(student=student).select_related('student_course__course_offering__course')
            if period:
                rows = rows.filter(created_at__date__gte=period.start_date, created_at__date__lte=period.end_date)
            rows, paging = paginate(request, rows.order_by('-created_at'))
            items = [record_payload(r) for r in rows]
        else:
            rows = SelectionRequest.objects.filter(student=student, request_status='advice_available')
            if period:
                rows = rows.filter(created_at__date__gte=period.start_date, created_at__date__lte=period.end_date)
            rows, paging = paginate(request, rows.order_by('-created_at'))
            items = [request_data(r) for r in rows]
        return Response({'type': kind, 'items': items, 'paging': paging,
                         'periods': [{'id': str(p.pk), 'label': p.label} for p in AcademicPeriod.objects.order_by('-start_date')],
                         'note': 'Predictions are estimates, not grades. Advice is not a decision.'})

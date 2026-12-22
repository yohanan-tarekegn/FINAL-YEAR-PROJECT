from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import AuditLog, Role
from accounts.permissions import role_required
from . import importer


class ImportView(APIView):
    """Administrator-only. `commit: false` only checks the file and saves nothing."""
    permission_classes = [role_required(Role.ADMIN)]

    def get(self, request):
        return Response({'kinds': [{'kind': k, 'required': r, 'optional': o} for k, (r, o) in importer.FORMATS.items()]})

    def post(self, request):
        kind, content = request.data.get('kind'), request.data.get('content')
        name = str(request.data.get('file_name') or 'upload.csv')[:120]
        if not isinstance(content, str) or not name.lower().endswith('.csv'):
            return Response({'detail': 'Only CSV files are supported.'}, status=400)
        commit = request.data.get('commit') is True
        try:
            report = importer.run(kind, content, commit)
        except importer.ImportFileError as e:
            return Response({'detail': str(e)}, status=400)
        if commit:
            AuditLog.record('data_import', actor=request.user, resource_type='Import', file_name=name, kind=kind,
                            accepted=report['accepted'], rejected=report['rejected_count'])
        return Response(report)

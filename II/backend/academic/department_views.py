"""Department head: curriculum, courses and prerequisites, offerings and lecturer assignment (FR-66 to FR-71).

A head works only on the curricula and offerings of the own department. A head can see no student data, prediction, advice or
external factor: nothing in this module reads them."""
from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from rest_framework import serializers, status
from rest_framework.exceptions import PermissionDenied
from rest_framework.parsers import JSONParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.paging import paginate
from accounts.models import AuditLog, Role
from accounts.permissions import role_required
from . import csvio
from .models import (AcademicPeriod, Course, CourseOffering, CurriculumCourse, CurriculumVersion, Prerequisite,
                     Programme, Staff)

HEAD = [role_required(Role.HEAD)]
DIFFICULTIES = ('easy', 'medium', 'hard')
LOCKED = 'A published curriculum cannot be changed. Create a new version instead.'


def department_of(request):
    staff = getattr(request.user, 'staff_profile', None)
    if staff is None or staff.department_id is None:
        raise PermissionDenied('Your account has no department. Contact the project team.')
    return staff.department


def _own_version(request, pk):
    dept = department_of(request)
    return get_object_or_404(CurriculumVersion.objects.select_related('programme'), pk=pk, programme__department=dept)


def _bad(message, **extra):
    return Response({'detail': message, **extra}, status=status.HTTP_400_BAD_REQUEST)


def prerequisite_edges(replace=None):
    """The whole prerequisite graph as {course code: set of required codes}. `replace` swaps in new sets for some courses."""
    edges = {}
    for pre in Prerequisite.objects.select_related('course', 'prerequisite_course'):
        edges.setdefault(pre.course.course_code, set()).add(pre.prerequisite_course.course_code)
    edges.update({k: set(v) for k, v in (replace or {}).items()})
    return edges


def cycle_message(cycle):
    return 'These courses require each other in a circle: ' + ' needs '.join(cycle) + '.'


def course_departments(course):
    return set(CurriculumCourse.objects.filter(course=course).values_list('curriculum_version__programme__department_id', flat=True))


def course_in_published_curriculum(course):
    return CurriculumCourse.objects.filter(course=course).exclude(curriculum_version__status=CurriculumVersion.DRAFT).exists()


def editable_by(dept, course):
    """A course used by another department's curricula is shared: only that wider group may change it, so refuse here."""
    return course_departments(course) <= {dept.pk}


# ---- programmes ---------------------------------------------------------------------------------------------------

class ProgrammesView(APIView):
    permission_classes = HEAD

    def get(self, request):
        dept = department_of(request)
        return Response({'department': {'code': dept.code, 'name': dept.name},
                         'programmes': [{'id': str(p.pk), 'name': p.name} for p in dept.programmes.order_by('name')]})

    def post(self, request):
        dept = department_of(request)
        name = str(request.data.get('name', '')).strip()
        if not name or len(name) > 150:
            return _bad('Enter the programme name (up to 150 characters).')
        if dept.programmes.filter(name__iexact=name).exists():
            return _bad('This programme already exists.')
        p = Programme.objects.create(department=dept, name=name)
        return Response({'id': str(p.pk), 'name': p.name}, status=status.HTTP_201_CREATED)


# ---- curricula ----------------------------------------------------------------------------------------------------

def version_summary(v):
    return {'id': str(v.pk), 'programme': {'id': str(v.programme_id), 'name': v.programme.name}, 'version_label': v.version_label,
            'effective_year': v.effective_year, 'status': v.status}


def version_detail(v):
    rows = list(v.courses.select_related('course').order_by('year_level', 'semester', 'course__course_code'))
    prereqs = {}
    for pre in Prerequisite.objects.filter(course__in=[r.course_id for r in rows]).select_related('prerequisite_course'):
        prereqs.setdefault(pre.course_id, []).append(pre.prerequisite_course.course_code)
    return {**version_summary(v), 'total_credits': sum(r.course.credit_hours for r in rows), 'course_count': len(rows),
            'prerequisite_count': sum(len(x) for x in prereqs.values()), 'unlabelled_count': sum(1 for r in rows if not r.difficulty_label),
            'courses': [{'course_id': str(r.course_id), 'course_code': r.course.course_code, 'title': r.course.title,
                         'credit_hours': r.course.credit_hours, 'year_level': r.year_level, 'semester': r.semester,
                         'is_required': r.is_required, 'difficulty_label': r.difficulty_label,
                         'prerequisites': sorted(prereqs.get(r.course_id, []))} for r in rows]}


class VersionSerializer(serializers.Serializer):
    programme = serializers.UUIDField()
    version_label = serializers.CharField(max_length=40)
    effective_year = serializers.IntegerField(min_value=1990, max_value=2100)
    copy_from = serializers.UUIDField(required=False, allow_null=True)


class CurriculaView(APIView):
    permission_classes = HEAD

    def get(self, request):
        dept = department_of(request)
        versions = CurriculumVersion.objects.filter(programme__department=dept).select_related('programme').order_by('programme__name', '-effective_year')
        page, paging = paginate(request, versions)
        return Response({'versions': [version_summary(v) for v in page], 'paging': paging})

    @transaction.atomic
    def post(self, request):
        dept = department_of(request)
        form = VersionSerializer(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        programme = get_object_or_404(Programme, pk=d['programme'], department=dept)
        label = d['version_label'].strip()
        if not label:
            return _bad('Enter a name for the version.')
        if CurriculumVersion.objects.filter(programme=programme, version_label__iexact=label).exists():
            return _bad('This programme already has a version with this name.')
        v = CurriculumVersion.objects.create(programme=programme, version_label=label, effective_year=d['effective_year'])
        if d.get('copy_from'):
            source = get_object_or_404(CurriculumVersion, pk=d['copy_from'], programme__department=dept)
            CurriculumCourse.objects.bulk_create([CurriculumCourse(curriculum_version=v, course_id=r.course_id, year_level=r.year_level,
                                                                   semester=r.semester, is_required=r.is_required, difficulty_label=r.difficulty_label) for r in source.courses.all()])
        return Response(version_detail(v), status=status.HTTP_201_CREATED)


class CurriculumView(APIView):
    permission_classes = HEAD

    def get(self, request, pk):
        return Response(version_detail(_own_version(request, pk)))

    def delete(self, request, pk):
        v = _own_version(request, pk)
        if v.status != CurriculumVersion.DRAFT:
            return _bad('Only a draft can be deleted. Retire a published version instead.')
        if v.students.exists():
            return _bad('Students follow this version.')
        v.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class RowSerializer(serializers.Serializer):
    course_code = serializers.CharField(max_length=20)
    year_level = serializers.IntegerField(min_value=1, max_value=6)
    semester = serializers.IntegerField(min_value=1, max_value=3)
    is_required = serializers.BooleanField(default=True)
    difficulty_label = serializers.ChoiceField(choices=[*DIFFICULTIES, ''], required=False, allow_blank=True, default='')
    title = serializers.CharField(max_length=150, required=False, allow_blank=True)
    credit_hours = serializers.IntegerField(min_value=1, max_value=30, required=False)


class CurriculumRowsView(APIView):
    """Add a course to a draft. A course that does not exist yet is created when the title and credit hours are given."""

    permission_classes = HEAD

    @transaction.atomic
    def post(self, request, pk):
        v = _own_version(request, pk)
        if v.status != CurriculumVersion.DRAFT:
            return _bad(LOCKED)
        form = RowSerializer(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        code = d['course_code'].strip().upper()
        course = Course.objects.filter(course_code__iexact=code).first()
        if course is None:
            if not d.get('title') or not d.get('credit_hours'):
                return _bad('This course does not exist yet. Give its title and credit hours to create it.')
            course = Course.objects.create(course_code=code, title=d['title'].strip(), credit_hours=d['credit_hours'])
        if v.courses.filter(course=course).exists():
            return _bad('This course is already in the curriculum.')
        CurriculumCourse.objects.create(curriculum_version=v, course=course, year_level=d['year_level'], semester=d['semester'],
                                        is_required=d['is_required'], difficulty_label=d.get('difficulty_label', ''))
        return Response(version_detail(v), status=status.HTTP_201_CREATED)


class CurriculumRowView(APIView):
    permission_classes = HEAD

    def patch(self, request, pk, course_id):
        v = _own_version(request, pk)
        if v.status != CurriculumVersion.DRAFT:
            return _bad(LOCKED)
        row = get_object_or_404(CurriculumCourse, curriculum_version=v, course_id=course_id)
        form = RowSerializer(data={'course_code': 'x', 'year_level': row.year_level, 'semester': row.semester,
                                   'is_required': row.is_required, **request.data}, partial=True)
        form.is_valid(raise_exception=True)
        for field in ('year_level', 'semester', 'is_required', 'difficulty_label'):
            if field in form.validated_data and field in request.data:
                setattr(row, field, form.validated_data[field])
        row.save()
        return Response(version_detail(v))

    def delete(self, request, pk, course_id):
        v = _own_version(request, pk)
        if v.status != CurriculumVersion.DRAFT:
            return _bad(LOCKED)
        get_object_or_404(CurriculumCourse, curriculum_version=v, course_id=course_id).delete()
        return Response(version_detail(v))


def publish_problems(v):
    """Blocking problems and warnings for a draft."""
    blocking, warnings = [], []
    rows = list(v.courses.select_related('course'))
    if not rows:
        blocking.append('The curriculum has no courses.')
    cycle = csvio.find_cycle(prerequisite_edges())
    if cycle:
        blocking.append(cycle_message(cycle))
    unlabelled = [r.course.course_code for r in rows if not r.difficulty_label]
    if unlabelled:
        warnings.append(f'{len(unlabelled)} course(s) have no difficulty label (easy, medium or hard): ' + ', '.join(sorted(unlabelled)[:8]) +
                        ('...' if len(unlabelled) > 8 else '') + '. Advice that needs the difficulty cannot use them until you label them.')
    where = {r.course.course_code: (r.year_level, r.semester) for r in rows}
    for pre in Prerequisite.objects.filter(course__in=[r.course_id for r in rows]).select_related('course', 'prerequisite_course'):
        a, b = pre.course.course_code, pre.prerequisite_course.course_code
        if b in where and where[b] >= where[a]:
            warnings.append(f'{a} is planned in the same or an earlier semester than its prerequisite {b}.')
    return blocking, warnings


def _publish(v, staff):
    v.status, v.published_by = CurriculumVersion.PUBLISHED, staff
    v.save(update_fields=['status', 'published_by'])


class CurriculumPublishView(APIView):
    permission_classes = HEAD

    def get(self, request, pk):
        v = _own_version(request, pk)
        blocking, warnings = publish_problems(v)
        return Response({'can_publish': v.status == CurriculumVersion.DRAFT and not blocking, 'blocking': blocking, 'warnings': warnings})

    @transaction.atomic
    def post(self, request, pk):
        v = _own_version(request, pk)
        if v.status != CurriculumVersion.DRAFT:
            return _bad('Only a draft can be published.')
        blocking, _ = publish_problems(v)
        if blocking:
            return _bad(blocking[0], blocking=blocking)
        _publish(v, request.user.staff_profile)
        AuditLog.record('curriculum_published', actor=request.user, resource_type='CurriculumVersion', resource_id=v.pk)
        return Response(version_detail(v))


class CurriculumRetireView(APIView):
    permission_classes = HEAD

    def post(self, request, pk):
        v = _own_version(request, pk)
        if v.status != CurriculumVersion.PUBLISHED:
            return _bad('Only a published version can be retired.')
        v.status = CurriculumVersion.RETIRED
        v.save(update_fields=['status'])
        AuditLog.record('curriculum_retired', actor=request.user, resource_type='CurriculumVersion', resource_id=v.pk)
        return Response(version_detail(v))


# ---- curriculum file ----------------------------------------------------------------------------------------------

UPLOAD_COLUMNS = ['course_code', 'title', 'credit_hours', 'year_level', 'semester', 'is_required']
YES, NO = {'yes', 'y', 'true', '1', 'required'}, {'no', 'n', 'false', '0', 'elective'}


def read_curriculum_file(upload, dept):
    """Returns (rows, problems). Every row is checked against the file and the database; nothing is saved here."""
    raw = csvio.read_rows(upload, UPLOAD_COLUMNS, ['prerequisites', 'difficulty'])
    problems, rows, seen = [], [], {}
    for number, r in raw:
        errs = []
        code = r['course_code'].upper()
        if not code or len(code) > 20:
            errs.append('The course code is empty or longer than 20 characters.')
        if code in seen:
            errs.append(f'The course {code} is already in row {seen[code]}.')
        seen.setdefault(code, number)
        title = r['title']
        if not title or len(title) > 150:
            errs.append('The title is empty or longer than 150 characters.')
        values = {}
        for name, low, high in (('credit_hours', 1, 30), ('year_level', 1, 6), ('semester', 1, 3)):
            try:
                values[name] = int(r[name])
                if not low <= values[name] <= high:
                    raise ValueError
            except ValueError:
                errs.append(f'{name} must be a whole number from {low} to {high}.')
        flag = r['is_required'].lower()
        if flag not in YES | NO:
            errs.append('is_required must be yes or no.')
        difficulty = r.get('difficulty', '').strip().lower()
        if difficulty and difficulty not in DIFFICULTIES:
            errs.append('difficulty must be easy, medium or hard, or left empty.')
        prereqs = [c.strip().upper() for c in r.get('prerequisites', '').replace(',', ';').split(';') if c.strip()]
        if code in prereqs:
            errs.append('A course cannot be its own prerequisite.')
        rows.append({'row': number, 'course_code': code, 'title': title, 'prerequisites': prereqs, 'difficulty_label': difficulty, 'is_required': flag in YES, **values})
        problems.extend({'row': number, 'message': m} for m in errs)
    codes = {r['course_code'] for r in rows}
    existing = {c.course_code.upper(): c for c in Course.objects.filter(course_code__in=codes | {p for r in rows for p in r['prerequisites']})}
    changed = {}
    for r in rows:
        course = existing.get(r['course_code'])
        if course and (course.title != r['title'] or course.credit_hours != r.get('credit_hours')):
            problems.append({'row': r['row'], 'message': f'{r["course_code"]} already exists with a different title or credit hours. '
                                                         'Change it on the Courses page, or fix this row.'})
        for p in r['prerequisites']:
            if p not in codes and p not in existing:
                problems.append({'row': r['row'], 'message': f'The prerequisite {p} is not in the file and does not exist.'})
        if course and not editable_by(dept, course):
            if set(r['prerequisites']) != set(prerequisite_edges().get(course.course_code, set())):
                problems.append({'row': r['row'], 'message': f'{r["course_code"]} is also used by another department, so its prerequisites cannot be changed here.'})
        changed[r['course_code']] = set(r['prerequisites'])
    if not problems:
        cycle = csvio.find_cycle(prerequisite_edges(changed))
        if cycle:
            problems.append({'row': None, 'message': cycle_message(cycle)})
    return rows, problems


class CurriculumUploadView(APIView):
    """`mode=check` previews the file. `mode=publish` loads it into the draft and publishes it, or does nothing if any row has a problem."""

    permission_classes = HEAD
    parser_classes = [MultiPartParser, JSONParser]

    @transaction.atomic
    def post(self, request, pk):
        v = _own_version(request, pk)
        if v.status != CurriculumVersion.DRAFT:
            return _bad(LOCKED)
        mode = request.data.get('mode', 'check')
        if mode not in ('check', 'publish'):
            return _bad('The mode must be check or publish.')
        rows, problems = read_curriculum_file(request.FILES.get('file'), department_of(request))
        if problems:
            return Response({'detail': f'{len(problems)} problem(s) found. Nothing was saved.', 'ok': False, 'errors': problems},
                            status=status.HTTP_400_BAD_REQUEST)
        preview = [{k: r[k] for k in ('row', 'course_code', 'title', 'credit_hours', 'year_level', 'semester', 'is_required', 'difficulty_label', 'prerequisites')}
                   for r in rows]
        if mode == 'check':
            return Response({'ok': True, 'saved': False, 'count': len(rows), 'preview': preview})
        v.courses.all().delete()
        by_code = {}
        for r in rows:
            course = Course.objects.filter(course_code__iexact=r['course_code']).first() or Course.objects.create(
                course_code=r['course_code'], title=r['title'], credit_hours=r['credit_hours'])
            by_code[r['course_code']] = course
            CurriculumCourse.objects.create(curriculum_version=v, course=course, year_level=r['year_level'], semester=r['semester'],
                                            is_required=r['is_required'], difficulty_label=r['difficulty_label'])
        for r in rows:
            Prerequisite.objects.filter(course=by_code[r['course_code']]).delete()
            for p in r['prerequisites']:
                Prerequisite.objects.create(course=by_code[r['course_code']], prerequisite_course=by_code.get(p) or Course.objects.get(course_code__iexact=p))
        _publish(v, request.user.staff_profile)
        AuditLog.record('curriculum_published', actor=request.user, resource_type='CurriculumVersion', resource_id=v.pk)
        return Response({'ok': True, 'saved': True, 'count': len(rows)}, status=status.HTTP_201_CREATED)


class CurriculumTemplateView(APIView):
    permission_classes = HEAD

    def get(self, request):
        text = ('course_code,title,credit_hours,year_level,semester,is_required,prerequisites,difficulty\n'
                'SAMPLE-101,Sample introduction,4,1,1,yes,,easy\n'
                'SAMPLE-201,Sample second course,4,1,2,yes,SAMPLE-101,hard\n')
        res = HttpResponse(text, content_type='text/csv')
        res['Content-Disposition'] = 'attachment; filename="curriculum-template.csv"'
        return res


# ---- courses and prerequisites ------------------------------------------------------------------------------------

def course_data(c, dept):
    pres = sorted(p.prerequisite_course.course_code for p in c.prerequisites.all())
    return {'id': str(c.pk), 'course_code': c.course_code, 'title': c.title, 'credit_hours': c.credit_hours, 'prerequisites': pres,
            'can_edit': editable_by(dept, c), 'title_locked': course_in_published_curriculum(c)}


class CoursesView(APIView):
    permission_classes = HEAD

    def get(self, request):
        dept = department_of(request)
        qs = Course.objects.prefetch_related('prerequisites__prerequisite_course').order_by('course_code')
        q = request.query_params.get('q', '').strip()
        if q:
            qs = qs.filter(Q(course_code__icontains=q) | Q(title__icontains=q))
        else:  # without a search, show the courses of this department's curricula and courses in no curriculum yet
            qs = qs.filter(Q(curriculum_rows__curriculum_version__programme__department=dept) | Q(curriculum_rows__isnull=True)).distinct()
        page, paging = paginate(request, qs)
        return Response({'courses': [course_data(c, dept) for c in page], 'paging': paging})

    def post(self, request):
        dept = department_of(request)
        code, title = str(request.data.get('course_code', '')).strip().upper(), str(request.data.get('title', '')).strip()
        try:
            hours = int(request.data.get('credit_hours'))
        except (TypeError, ValueError):
            hours = 0
        if not code or len(code) > 20 or not title or len(title) > 150 or not 1 <= hours <= 30:
            return _bad('Enter a course code (up to 20 characters), a title and credit hours from 1 to 30.')
        if Course.objects.filter(course_code__iexact=code).exists():
            return _bad('A course with this code already exists.')
        return Response(course_data(Course.objects.create(course_code=code, title=title, credit_hours=hours), dept), status=status.HTTP_201_CREATED)


class CourseView(APIView):
    permission_classes = HEAD

    def patch(self, request, pk):
        dept = department_of(request)
        c = get_object_or_404(Course, pk=pk)
        if not editable_by(dept, c):
            raise PermissionDenied('This course is used by another department.')
        if course_in_published_curriculum(c):
            return _bad('This course is in a published curriculum, so its title and credit hours cannot change.')
        title = str(request.data.get('title', c.title)).strip()
        try:
            hours = int(request.data.get('credit_hours', c.credit_hours))
        except (TypeError, ValueError):
            hours = 0
        if not title or len(title) > 150 or not 1 <= hours <= 30:
            return _bad('Enter a title and credit hours from 1 to 30.')
        c.title, c.credit_hours = title, hours
        c.save()
        return Response(course_data(c, dept))


class PrerequisitesView(APIView):
    """Replace the prerequisites of one course. A circle (A needs B needs A) is refused with the courses named."""

    permission_classes = HEAD

    @transaction.atomic
    def put(self, request, pk):
        dept = department_of(request)
        c = get_object_or_404(Course, pk=pk)
        if not editable_by(dept, c):
            raise PermissionDenied('This course is used by another department.')
        codes = request.data.get('prerequisites', [])
        if not isinstance(codes, list) or not all(isinstance(x, str) for x in codes) or len(codes) > 20:
            return _bad('Send the prerequisites as a list of course codes.')
        codes = sorted({x.strip().upper() for x in codes if x.strip()})
        if c.course_code.upper() in codes:
            return _bad('A course cannot be its own prerequisite.')
        found = {x.course_code.upper(): x for x in Course.objects.filter(course_code__in=codes)}
        missing = [x for x in codes if x not in found]
        if missing:
            return _bad('These courses do not exist: ' + ', '.join(missing) + '.')
        cycle = csvio.find_cycle(prerequisite_edges({c.course_code: set(codes)}))
        if cycle:
            return _bad(cycle_message(cycle), cycle=cycle)
        if CurriculumCourse.objects.filter(course=c, curriculum_version__status=CurriculumVersion.PUBLISHED).exists():
            return _bad('This course is in a published curriculum, so its prerequisites cannot change. Create a new version.')
        c.prerequisites.all().delete()
        Prerequisite.objects.bulk_create([Prerequisite(course=c, prerequisite_course=found[x]) for x in codes])
        return Response(course_data(Course.objects.prefetch_related('prerequisites__prerequisite_course').get(pk=c.pk), dept))

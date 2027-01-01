"""Student data entry (FR-09 to FR-16): courses, assessment marks, semester results, external factors and the programme.

Everything here is entered by the student and is labelled student-reported; none of it is an official record. Every query is
limited to the logged-in student, so another student's record answers 404 whatever its identifier. Nothing in this module writes
to prediction tables. External-factor values are never written to the audit log or to any message."""
from decimal import Decimal

from django.db import transaction
from django.db.models import Sum
from django.shortcuts import get_object_or_404
from rest_framework import serializers, status
from rest_framework.response import Response
from rest_framework.views import APIView

from accounts.models import AuditLog, Role
from accounts.permissions import role_required
from accounts.registration import NOTICE
from academic.models import (AcademicPeriod, AssessmentMark, CourseOffering, CurriculumCourse, CurriculumVersion, ExternalFactor, ExternalFactorCategory,
                             Programme, SemesterResult, Student, StudentCourse)

MAX_GRADE_POINT = Decimal('4.00')  # upper bound of the grade-point scale used for range checks only; no grade-to-point table is assumed
MAX_WEIGHT_TOTAL = Decimal('100')
NEXT = {StudentCourse.PLANNED: {StudentCourse.IN_PROGRESS, StudentCourse.DROPPED},
        StudentCourse.IN_PROGRESS: {StudentCourse.COMPLETED, StudentCourse.DROPPED},
        StudentCourse.COMPLETED: set(), StudentCourse.DROPPED: set()}  # Figure 4.2
SOURCE = 'student_reported'


def student_of(request):
    return Student.objects.select_related('curriculum_version__programme__department').filter(user=request.user).first()


class StudentView(APIView):
    permission_classes = [role_required(Role.STUDENT)]

    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def student(self, request):
        s = student_of(request)
        if s is None:
            from rest_framework.exceptions import NotFound
            raise NotFound('No student profile is linked to this account.')
        return s


def audit(request, action, obj):
    """Records that something changed, never what it was."""
    AuditLog.record(action, actor=request.user, resource_type=type(obj).__name__, resource_id=obj.pk)


def bad(message):
    return Response({'detail': message}, status=status.HTTP_400_BAD_REQUEST)


def not_draft(period):
    return period.status != AcademicPeriod.DRAFT


# ---- payloads -----------------------------------------------------------------------------------------------------

def mark_data(m):
    return {'id': str(m.pk), 'assessment_type': m.assessment_type, 'weight': float(m.weight),
            'mark': None if m.mark is None else float(m.mark), 'due_at': m.due_at}


def course_data(c):
    o = c.course_offering
    return {'id': str(c.pk), 'offering_id': str(o.pk), 'course_code': o.course.course_code, 'title': o.course.title,
            'credit_hours': o.course.credit_hours, 'section': o.section, 'period': {'id': str(o.academic_period_id), 'label': o.academic_period.label},
            'attempt_number': c.attempt_number, 'study_hours_range': c.study_hours_range, 'attendance_range': c.attendance_range,
            'course_status': c.course_status, 'final_grade': c.final_grade,
            'grade_point': None if c.grade_point is None else float(c.grade_point), 'next_statuses': sorted(NEXT[c.course_status]),
            'marks': [mark_data(m) for m in c.marks.all()], 'source': SOURCE}


def result_data(r):
    return {'id': str(r.pk), 'period': {'id': str(r.academic_period_id), 'label': r.academic_period.label},
            'semester_gpa': float(r.semester_gpa), 'cgpa': None if r.cgpa is None else float(r.cgpa), 'credits_taken': r.credits_taken,
            'source': SOURCE}


def factor_data(f):
    return {'id': str(f.pk), 'period': {'id': str(f.academic_period_id), 'label': f.academic_period.label}, 'categories': f.category_list,
            'impact_level': f.impact_level, 'share_with_lecturer': f.share_with_lecturer}


def programme_options(student):
    """Programmes that have a published curriculum for the student's admission year: the newest version that starts at or before it."""
    out = []
    for p in Programme.objects.select_related('department').order_by('department__code', 'name'):
        v = (p.curriculum_versions.filter(status=CurriculumVersion.PUBLISHED, effective_year__lte=student.admission_year)
             .order_by('-effective_year').first())
        if v:
            out.append({'programme_id': str(p.pk), 'name': p.name, 'department': p.department.name, 'curriculum_version_id': str(v.pk),
                        'version_label': v.version_label})
    return out


def own_courses(student):
    return (StudentCourse.objects.filter(student=student).select_related('course_offering__course', 'course_offering__academic_period')
            .prefetch_related('marks').order_by('course_offering__academic_period__start_date', 'course_offering__course__course_code'))


def offering_choices(student):
    if not student.curriculum_version_id:
        return []
    taken = set(StudentCourse.objects.filter(student=student).values_list('course_offering_id', flat=True))
    in_curriculum = CurriculumCourse.objects.filter(curriculum_version_id=student.curriculum_version_id).values('course_id')
    offerings = (CourseOffering.objects.filter(course_id__in=in_curriculum).exclude(academic_period__status=AcademicPeriod.DRAFT)
                 .exclude(pk__in=taken).select_related('course', 'academic_period').order_by('-academic_period__start_date', 'course__course_code'))
    return [{'id': str(o.pk), 'label': f'{o.course.course_code} {o.course.title}, section {o.section}', 'period_id': str(o.academic_period_id),
             'period_label': o.academic_period.label} for o in offerings]


class AcademicDataView(StudentView):
    def get(self, request):
        s = self.student(request)
        periods = AcademicPeriod.objects.exclude(status=AcademicPeriod.DRAFT).order_by('-start_date')
        return Response({
            'source': SOURCE, 'notice': NOTICE,
            'study_stage': s.study_stage, 'admission_year': s.admission_year,
            'programme': None if s.curriculum_version_id is None else {
                'name': s.curriculum_version.programme.name, 'department': s.curriculum_version.programme.department.name,
                'version_label': s.curriculum_version.version_label},
            'programme_options': programme_options(s),
            'courses': [course_data(c) for c in own_courses(s)],
            'offering_choices': offering_choices(s),
            'periods': [{'id': str(p.pk), 'label': p.label} for p in periods],
            'semester_results': [result_data(r) for r in SemesterResult.objects.filter(student=s).select_related('academic_period')
                                 .order_by('academic_period__start_date')],
            'external_factors': [factor_data(f) for f in ExternalFactor.objects.filter(student=s).select_related('academic_period')
                                 .prefetch_related('categories').order_by('academic_period__start_date')],
            'assessment_types': list(AssessmentMark.TYPES), 'factor_categories': list(ExternalFactor.CATEGORIES),
        })


class ProgrammeView(StudentView):
    def put(self, request):
        s = self.student(request)
        choice = next((o for o in programme_options(s) if o['programme_id'] == str(request.data.get('programme_id'))), None)
        if choice is None:
            return bad('Choose a programme from the list. It must have a published curriculum for your admission year.')
        s.curriculum_version_id = choice['curriculum_version_id']
        s.save(update_fields=['curriculum_version'])
        audit(request, 'student_programme_changed', s)
        return Response({'programme': choice['name'], 'department': choice['department'], 'version_label': choice['version_label']})


# ---- courses ------------------------------------------------------------------------------------------------------

def grade_error(status_, grade, point):
    if status_ == StudentCourse.COMPLETED:
        if not grade or point is None:
            return 'Enter the final grade and its grade point to complete a course.'
    elif grade or point is not None:
        return 'A final grade can be entered only for a completed course.'
    return None


class GradeFields(serializers.Serializer):
    final_grade = serializers.RegexField(r'^[A-Za-z][A-Za-z+\-]{0,2}$', max_length=3, required=False, allow_null=True, allow_blank=True,
                                         error_messages={'invalid': 'Write the grade as letters, for example B+ or Fx.'})
    grade_point = serializers.DecimalField(max_digits=3, decimal_places=2, min_value=Decimal('0'), max_value=MAX_GRADE_POINT,
                                           required=False, allow_null=True,
                                           error_messages={'max_value': 'The grade point cannot be above 4.00.',
                                                           'min_value': 'The grade point cannot be below 0.'})


class RangeFields(serializers.Serializer):
    study_hours_range = serializers.ChoiceField(choices=list(StudentCourse.STUDY_HOURS), required=False, allow_blank=True)
    attendance_range = serializers.ChoiceField(choices=list(StudentCourse.ATTENDANCE), required=False, allow_blank=True)


class CourseCreate(GradeFields, RangeFields):
    course_offering = serializers.UUIDField()
    course_status = serializers.ChoiceField(choices=[StudentCourse.PLANNED, StudentCourse.IN_PROGRESS, StudentCourse.COMPLETED])


class CourseEdit(GradeFields, RangeFields):
    attempt_number = serializers.IntegerField(min_value=1, max_value=20, required=False)
    course_status = serializers.ChoiceField(choices=list(StudentCourse.STATUSES), required=False)


class CoursesView(StudentView):
    @transaction.atomic
    def post(self, request):
        s = self.student(request)
        form = CourseCreate(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        if not s.curriculum_version_id:
            return bad('Choose your programme first. Courses are selected from its published curriculum.')
        offering = CourseOffering.objects.select_related('course', 'academic_period').filter(pk=d['course_offering']).first()
        if offering is None or not not_draft(offering.academic_period):
            return bad('Choose a course offering from the list.')
        if not CurriculumCourse.objects.filter(curriculum_version_id=s.curriculum_version_id, course=offering.course).exists():
            return bad('This course is not in your curriculum.')
        if StudentCourse.objects.filter(student=s, course_offering=offering).exists():
            return bad('You already entered this course offering. Edit that entry instead.')
        same = StudentCourse.objects.filter(student=s, course_offering__course=offering.course)
        if same.filter(course_status__in=[StudentCourse.PLANNED, StudentCourse.IN_PROGRESS]).exists():
            return bad('You already have this course planned or in progress.')
        grade, point = (d.get('final_grade') or None), d.get('grade_point')
        message = grade_error(d['course_status'], grade, point)
        if message:
            return bad(message)
        c = StudentCourse.objects.create(student=s, course_offering=offering, course_status=d['course_status'], final_grade=grade, grade_point=point,
                                         study_hours_range=d.get('study_hours_range', ''), attendance_range=d.get('attendance_range', ''),
                                         attempt_number=same.filter(course_status=StudentCourse.COMPLETED).count() + 1)
        audit(request, 'student_course_added', c)
        return Response(course_data(own_courses(s).get(pk=c.pk)), status=status.HTTP_201_CREATED)


class CourseView(StudentView):
    @transaction.atomic
    def patch(self, request, pk):
        s = self.student(request)
        c = get_object_or_404(own_courses(s), pk=pk)
        form = CourseEdit(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        new = d.get('course_status', c.course_status)
        if new != c.course_status and new not in NEXT[c.course_status]:
            return bad('This change is not allowed. A course moves from planned to in progress to completed, or to dropped.')
        grade = (d['final_grade'] or None) if 'final_grade' in d else c.final_grade
        point = d['grade_point'] if 'grade_point' in d else c.grade_point
        if new != StudentCourse.COMPLETED:
            grade, point = None, None
        message = grade_error(new, grade, point)
        if message:
            return bad(message)
        attempt = d.get('attempt_number', c.attempt_number)
        if attempt != c.attempt_number and StudentCourse.objects.filter(
                student=s, course_offering=c.course_offering, attempt_number=attempt).exclude(pk=c.pk).exists():
            return bad('You already entered this course offering with that attempt number.')
        c.course_status, c.final_grade, c.grade_point, c.attempt_number = new, grade, point, attempt
        c.study_hours_range = d.get('study_hours_range', c.study_hours_range)
        c.attendance_range = d.get('attendance_range', c.attendance_range)
        c.save()
        audit(request, 'student_course_changed', c)
        return Response(course_data(own_courses(s).get(pk=c.pk)))

    def delete(self, request, pk):
        s = self.student(request)
        c = get_object_or_404(StudentCourse, pk=pk, student=s)
        audit(request, 'student_course_deleted', c)
        c.delete()  # its marks go with it
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---- marks --------------------------------------------------------------------------------------------------------

class MarkForm(serializers.Serializer):
    assessment_type = serializers.ChoiceField(choices=list(AssessmentMark.TYPES))
    weight = serializers.DecimalField(max_digits=5, decimal_places=2, min_value=Decimal('0.01'), max_value=MAX_WEIGHT_TOTAL)
    mark = serializers.DecimalField(max_digits=5, decimal_places=2, min_value=Decimal('0'), required=False, allow_null=True)
    due_at = serializers.DateTimeField(required=False, allow_null=True)


def check_mark(course, d, exclude=None):
    others = course.marks.exclude(pk=exclude.pk) if exclude else course.marks.all()
    if course.course_status == StudentCourse.DROPPED:
        return 'A dropped course cannot have assessments.'
    if (others.aggregate(t=Sum('weight'))['t'] or Decimal('0')) + d['weight'] > MAX_WEIGHT_TOTAL:
        return 'The weights of the assessments of one course cannot add up to more than 100.'
    if d.get('mark') is not None and d['mark'] > d['weight']:
        return 'The mark cannot be higher than the maximum marks (the weight).'
    if others.filter(assessment_type=d['assessment_type'], weight=d['weight'], due_at=d.get('due_at')).exists():
        return 'This assessment was already entered.'
    return None


class MarksView(StudentView):
    def post(self, request, pk):
        s = self.student(request)
        course = get_object_or_404(own_courses(s), pk=pk)
        form = MarkForm(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        message = check_mark(course, d)
        if message:
            return bad(message)
        m = AssessmentMark.objects.create(student_course=course, **d)
        audit(request, 'student_mark_added', m)
        return Response(mark_data(m), status=status.HTTP_201_CREATED)


class MarkView(StudentView):
    def patch(self, request, pk):
        s = self.student(request)
        m = get_object_or_404(AssessmentMark.objects.select_related('student_course'), pk=pk, student_course__student=s)
        form = MarkForm(data={'assessment_type': m.assessment_type, 'weight': str(m.weight), 'mark': None if m.mark is None else str(m.mark),
                              'due_at': m.due_at, **request.data})
        form.is_valid(raise_exception=True)
        d = form.validated_data
        message = check_mark(m.student_course, d, exclude=m)
        if message:
            return bad(message)
        for k, v in d.items():
            setattr(m, k, v)
        m.save()
        audit(request, 'student_mark_changed', m)
        return Response(mark_data(m))

    def delete(self, request, pk):
        s = self.student(request)
        m = get_object_or_404(AssessmentMark, pk=pk, student_course__student=s)
        audit(request, 'student_mark_deleted', m)
        m.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---- semester results ---------------------------------------------------------------------------------------------

class ResultForm(serializers.Serializer):
    academic_period = serializers.UUIDField()
    semester_gpa = serializers.DecimalField(max_digits=3, decimal_places=2, min_value=Decimal('0'), max_value=MAX_GRADE_POINT)
    cgpa = serializers.DecimalField(max_digits=3, decimal_places=2, min_value=Decimal('0'), max_value=MAX_GRADE_POINT, required=False, allow_null=True)
    credits_taken = serializers.IntegerField(min_value=0, max_value=60)


class ResultsView(StudentView):
    def post(self, request):
        s = self.student(request)
        form = ResultForm(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        period = AcademicPeriod.objects.filter(pk=d.pop('academic_period')).exclude(status=AcademicPeriod.DRAFT).first()
        if period is None:
            return bad('Choose a semester from the list.')
        if SemesterResult.objects.filter(student=s, academic_period=period).exists():
            return bad('You already entered a result for this semester. Edit it instead.')
        r = SemesterResult.objects.create(student=s, academic_period=period, **d)
        audit(request, 'student_result_added', r)
        return Response(result_data(r), status=status.HTTP_201_CREATED)


class ResultView(StudentView):
    def patch(self, request, pk):
        s = self.student(request)
        r = get_object_or_404(SemesterResult.objects.select_related('academic_period'), pk=pk, student=s)
        form = ResultForm(data={'academic_period': str(r.academic_period_id), 'semester_gpa': str(r.semester_gpa),
                                'cgpa': None if r.cgpa is None else str(r.cgpa), 'credits_taken': r.credits_taken,
                                **{k: v for k, v in request.data.items() if k != 'academic_period'}})
        form.is_valid(raise_exception=True)
        d = form.validated_data
        d.pop('academic_period')
        for k, v in d.items():
            setattr(r, k, v)
        r.save()
        audit(request, 'student_result_changed', r)
        return Response(result_data(r))

    def delete(self, request, pk):
        s = self.student(request)
        r = get_object_or_404(SemesterResult, pk=pk, student=s)
        audit(request, 'student_result_deleted', r)
        r.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ---- external factors ---------------------------------------------------------------------------------------------

class FactorForm(serializers.Serializer):
    """Only these fields exist: no free text can be sent (NFR-17). Anything else is refused."""

    academic_period = serializers.UUIDField()
    categories = serializers.ListField(child=serializers.ChoiceField(choices=list(ExternalFactor.CATEGORIES)), allow_empty=True, max_length=len(ExternalFactor.CATEGORIES))
    impact_level = serializers.IntegerField(min_value=0, max_value=3)
    share_with_lecturer = serializers.BooleanField(required=False, default=False)

    def to_internal_value(self, data):
        extra = set(data) - set(self.fields)
        if extra:
            raise serializers.ValidationError({'detail': 'Only the ticked categories, the level and the sharing choice can be entered.'})
        return super().to_internal_value(data)


class FactorsView(StudentView):
    def post(self, request):
        s = self.student(request)
        form = FactorForm(data=request.data)
        form.is_valid(raise_exception=True)
        d = form.validated_data
        period = AcademicPeriod.objects.filter(pk=d.pop('academic_period')).exclude(status=AcademicPeriod.DRAFT).first()
        if period is None:
            return bad('Choose a semester from the list.')
        if ExternalFactor.objects.filter(student=s, academic_period=period).exists():
            return bad('You already made a statement for this semester. Edit it instead.')
        categories = sorted(set(d.pop('categories')))
        f = ExternalFactor.objects.create(student=s, academic_period=period, **d)
        ExternalFactorCategory.objects.bulk_create([ExternalFactorCategory(external_factor=f, category=c) for c in categories])
        audit(request, 'external_factor_added', f)
        return Response(factor_data(f), status=status.HTTP_201_CREATED)


class FactorView(StudentView):
    def patch(self, request, pk):
        s = self.student(request)
        f = get_object_or_404(ExternalFactor.objects.select_related('academic_period'), pk=pk, student=s)
        incoming = dict(request.data)
        if set(incoming) - {'categories', 'impact_level', 'share_with_lecturer'}:
            return bad('Only the ticked categories, the level and the sharing choice can be changed.')
        form = FactorForm(data={'academic_period': str(f.academic_period_id), 'categories': f.category_list, 'impact_level': f.impact_level,
                                'share_with_lecturer': f.share_with_lecturer, **incoming})
        form.is_valid(raise_exception=True)
        f.impact_level, f.share_with_lecturer = form.validated_data['impact_level'], form.validated_data['share_with_lecturer']
        f.save()
        f.categories.all().delete()
        ExternalFactorCategory.objects.bulk_create([ExternalFactorCategory(external_factor=f, category=c) for c in sorted(set(form.validated_data['categories']))])
        audit(request, 'external_factor_changed', f)
        return Response(factor_data(f))

    def delete(self, request, pk):
        s = self.student(request)
        f = get_object_or_404(ExternalFactor, pk=pk, student=s)
        audit(request, 'external_factor_deleted', f)
        f.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

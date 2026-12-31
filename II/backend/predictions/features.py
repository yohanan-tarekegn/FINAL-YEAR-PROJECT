"""Inputs for a prediction, built only from the student's own entered data (FR-19, FR-31).

No name, email or student number is ever included. Data recorded after the prediction point is left out: only marks for
assessments already due and only semester results of periods that started before the current one."""
from django.utils import timezone

from academic.models import AssessmentMark, ExternalFactor, Prerequisite, SemesterResult, StudentCourse
from .models import PredictionModel

# Plain-words labels for the indicators (FR-23). Only these names are accepted from the service.
FEATURE_TEXT = {
    'scored_fraction': 'Your marks so far in this course',
    'scored_weight': 'How much of the course has been assessed',
    'assessments_remaining': 'Assessments still to come',
    'prior_cgpa': 'Your CGPA before this semester',
    'prior_semester_gpa': 'Your GPA in the previous semester',
    'credit_hours': 'Credit hours of the course',
    'attempt_number': 'Number of attempts at the course',
    'missing_prerequisites': 'Prerequisites not completed',
    'courses_in_period': 'Number of courses this semester',
    'total_credits': 'Credit hours this semester',
    'mean_scored_fraction': 'Your average marks so far across courses',
    'external_factor_level': 'The level of the external factor you stated',
}
EXTERNAL = {'external_factor_level'}


class Rejected(Exception):
    """The request cannot be made, with the reason shown to the student (FR-28)."""


def _prior(student, period):
    rows = list(SemesterResult.objects.filter(student=student, academic_period__start_date__lt=period.start_date)
                .select_related('academic_period').order_by('-academic_period__start_date'))
    return rows[0] if rows else None


def _scored(student_course, now):
    marks = AssessmentMark.objects.filter(student_course=student_course, mark__isnull=False)
    return [m for m in marks if m.due_at is None or m.due_at <= now]  # nothing recorded after the prediction point


def _fraction(marks):
    weight = sum(float(m.weight) for m in marks)
    return (sum(float(m.mark) for m in marks) / weight if weight else None), weight


def _factor_level(student, period):
    levels = list(ExternalFactor.objects.filter(student=student, academic_period=period).values_list('impact_level', flat=True))
    return max(levels) if levels else 0


def course_features(student, sc, version):
    now = timezone.now()
    period = sc.course_offering.academic_period
    marks = _scored(sc, now)
    if not marks:
        raise Rejected('You have not entered any marks for this course yet, so there is not enough data for an estimate.')
    fraction, weight = _fraction(marks)
    prior = _prior(student, period)
    if prior is None:
        raise Rejected('You have not entered the result of an earlier semester, so there is not enough data for an estimate.')
    course = sc.course_offering.course
    missing = 0
    done = set(StudentCourse.objects.filter(student=student, course_status=StudentCourse.COMPLETED).values_list('course_offering__course_id', flat=True))
    for p in Prerequisite.objects.filter(course=course):
        missing += p.prerequisite_course_id not in done
    f = {'scored_fraction': round(fraction, 4), 'scored_weight': round(weight, 2),
         'assessments_remaining': AssessmentMark.objects.filter(student_course=sc, mark__isnull=True).count(),
         'prior_cgpa': float(prior.cgpa) if prior.cgpa is not None else None, 'prior_semester_gpa': float(prior.semester_gpa),
         'credit_hours': float(course.credit_hours), 'attempt_number': sc.attempt_number, 'missing_prerequisites': missing}
    if version.uses_external_factors:  # FR-24: only when the approved model was trained with them
        f['external_factor_level'] = _factor_level(student, period)
    return f, period


def semester_features(student, period, version):
    now = timezone.now()
    courses = list(StudentCourse.objects.filter(student=student, course_offering__academic_period=period)
                   .exclude(course_status=StudentCourse.DROPPED).select_related('course_offering__course'))
    if not courses:
        raise Rejected('You have no courses in the current semester, so there is nothing to estimate.')
    fractions = [fr for fr in (_fraction(_scored(c, now))[0] for c in courses) if fr is not None]
    if not fractions:
        raise Rejected('You have not entered any marks for this semester yet, so there is not enough data for an estimate.')
    prior = _prior(student, period)
    if prior is None:
        raise Rejected('You have not entered the result of an earlier semester, so there is not enough data for an estimate.')
    f = {'prior_cgpa': float(prior.cgpa) if prior.cgpa is not None else None, 'prior_semester_gpa': float(prior.semester_gpa),
         'courses_in_period': len(courses), 'total_credits': float(sum(c.course_offering.course.credit_hours for c in courses)),
         'mean_scored_fraction': round(sum(fractions) / len(fractions), 4)}
    if version.uses_external_factors:
        f['external_factor_level'] = _factor_level(student, period)
    return f, period


def task_of(kind):
    return PredictionModel.COURSE if kind == 'course' else PredictionModel.SEMESTER

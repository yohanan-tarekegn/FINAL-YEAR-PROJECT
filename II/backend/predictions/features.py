"""Inputs for a prediction, built only from the student's own entered data (FR-19, FR-31).

No name, email or student number is ever included. Data recorded after the prediction point is left out: only marks for
assessments already due and only semester results of periods that started before the current one."""
from django.utils import timezone

from academic.models import AssessmentMark, CurriculumCourse, ExternalFactor, ScheduleEvent, SemesterResult, StudentCourse
from .models import PredictionModel

# Plain-words labels for the indicators (FR-25). Only these names are accepted from the service. The first ten are the inputs of
# Table 4.4; the others are kept so that indicators stored earlier can still be shown.
FEATURE_TEXT = {
    'scored_fraction': 'Your marks so far in this course',
    'scored_weight': 'How much of the course has been marked',
    'prior_cgpa': 'Your CGPA before this semester',
    'course_difficulty': 'How difficult the department rates the course',
    'attempt_number': 'Number of attempts at the course',
    'total_credits': 'Credit hours this semester',
    'busiest_week': 'The busiest week of assignments, tests and examinations',
    'study_hours': 'Your weekly study hours for the course',
    'attendance': 'Your class attendance in the course',
    'external_factor_level': 'The level of the external factor you stated',
    'assessments_remaining': 'Assessments still to come',
    'prior_semester_gpa': 'Your GPA in the previous semester',
    'credit_hours': 'Credit hours of the course',
    'missing_prerequisites': 'Prerequisites not completed',
    'courses_in_period': 'Number of courses this semester',
    'mean_scored_fraction': 'Your average marks so far across courses',
}
EXTERNAL = {'external_factor_level'}
DIFFICULTY = {'easy': 1, 'medium': 2, 'hard': 3}
WEEK_DAYS = 7
MAX_WEIGHT = 100  # the weights of one course add up to at most 100


class Rejected(Exception):
    """The request cannot be made, with the reason shown to the student (FR-28)."""


def _prior(student, period):
    rows = list(SemesterResult.objects.filter(student=student, academic_period__start_date__lt=period.start_date)
                .select_related('academic_period').order_by('-academic_period__start_date'))
    return rows[0] if rows else None


def _scored(student_course, now):
    """Marks already entered and due. The final examination mark is never an input (it is recorded after the prediction point)."""
    marks = AssessmentMark.objects.filter(student_course=student_course, mark__isnull=False).exclude(assessment_type='final')
    return [m for m in marks if m.due_at is None or m.due_at <= now]


def _fraction(marks):
    weight = sum(float(m.weight) for m in marks)
    return (sum(float(m.mark) for m in marks) / weight if weight else None), weight


def _factor_level(student, period):
    levels = list(ExternalFactor.objects.filter(student=student, academic_period=period).values_list('impact_level', flat=True))
    return max(levels) if levels else 0


def busiest_week(student, period):
    """Most assignments, projects, tests and examinations due in any seven days of the semester (Table 4.4, input 7), from the
    deadlines the student entered and the published examination timetable."""
    courses = StudentCourse.objects.filter(student=student, course_offering__academic_period=period).exclude(course_status=StudentCourse.DROPPED)
    days = [timezone.localtime(m.due_at).date() for m in AssessmentMark.objects.filter(student_course__in=courses, due_at__isnull=False)]
    entered_exam = {m.student_course_id for m in AssessmentMark.objects.filter(student_course__in=courses, assessment_type__in=('mid', 'final'), due_at__isnull=False)}
    offerings = [c.course_offering_id for c in courses if c.pk not in entered_exam]  # an examination the student entered is not counted twice
    days += [timezone.localtime(e.starts_at).date() for e in
             ScheduleEvent.objects.filter(course_offering_id__in=offerings, event_type=ScheduleEvent.EXAMINATION)]
    days.sort()
    best = 0
    for i, d in enumerate(days):
        best = max(best, sum(1 for x in days[i:] if (x - d).days < WEEK_DAYS))
    return best


def _require(value, message):
    if value in (None, ''):
        raise Rejected(message)
    return value


def course_features(student, sc, version):
    """The inputs of Table 4.4. Inputs 1 to 6 always; 7 to 10 only when the approved model was trained with them (FR-26)."""
    now = timezone.now()
    period = sc.course_offering.academic_period
    marks = _scored(sc, now)
    if not marks:
        raise Rejected('You have not entered any marks for this course yet, so there is not enough data for an estimate.')
    fraction, weight = _fraction(marks)
    prior = _prior(student, period)
    if prior is None or prior.cgpa is None:
        raise Rejected('You have not entered the CGPA of an earlier semester, so there is not enough data for an estimate.')
    course = sc.course_offering.course
    label = (CurriculumCourse.objects.filter(curriculum_version_id=student.curriculum_version_id, course=course)
             .values_list('difficulty_label', flat=True).first())
    if label not in DIFFICULTY:
        raise Rejected('The department has not given this course a difficulty label yet, so an estimate cannot be made.')
    credits = sum(c.course_offering.course.credit_hours for c in StudentCourse.objects.filter(
        student=student, course_offering__academic_period=period).exclude(course_status=StudentCourse.DROPPED).select_related('course_offering__course'))
    f = {'scored_fraction': round(fraction, 4), 'scored_weight': round(min(weight / float(MAX_WEIGHT), 1.0), 4),
         'prior_cgpa': float(prior.cgpa), 'course_difficulty': DIFFICULTY[label], 'attempt_number': sc.attempt_number,
         'total_credits': float(credits)}
    if version.uses_external_factors:  # the full feature set
        _require(sc.study_hours_range, 'Select your weekly study hours for this course first. The approved model uses them.')
        _require(sc.attendance_range, 'Select your class attendance for this course first. The approved model uses it.')
        f['busiest_week'] = busiest_week(student, period)
        f['study_hours'] = StudentCourse.STUDY_HOURS.index(sc.study_hours_range) + 1
        f['attendance'] = StudentCourse.ATTENDANCE.index(sc.attendance_range) + 1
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

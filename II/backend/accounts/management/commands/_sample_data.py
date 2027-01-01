"""Fictional academic records for the development seed. Nothing here is real student data."""
from datetime import date, timedelta
from decimal import Decimal as D

from django.utils import timezone

from academic.models import (AcademicPeriod, AssessmentMark, Course, CourseOffering, CurriculumCourse, CurriculumVersion,
                             ExternalFactor, ExternalFactorCategory, Prerequisite, SemesterResult, StudentCourse)
from planning.models import StudyPlan, StudyPlanItem
from predictions.models import ModelVersion, PredictionModel, PredictionRequest, PredictionResult, RiskIndicator

PERIODS = [  # academic_year, semester (number), start, end, status
    ('2023/24', 1, date(2023, 9, 4), date(2024, 1, 20), 'closed'),
    ('2023/24', 2, date(2024, 2, 5), date(2024, 6, 20), 'closed'),
    ('2024/25', 1, date(2024, 9, 4), date(2025, 1, 20), 'closed'),
    ('2024/25', 2, date(2025, 2, 5), date(2025, 6, 20), 'closed'),
    ('2025/26', 1, date(2025, 9, 4), date(2026, 1, 20), 'closed'),
    ('2025/26', 2, date(2026, 2, 5), date(2026, 6, 20), 'closed'),
    ('2026/27', 1, date(2026, 9, 7), date(2027, 2, 12), 'published'),
]
# credits, semester GPA, cumulative GPA for the six closed periods
HISTORY = [(18, '3.12', '3.12'), (18, '3.28', '3.20'), (18, '3.05', '3.15'),
           (18, '3.41', '3.22'), (17, '3.36', '3.25'), (17, '3.52', '3.29')]
# code, title, credits, [(assessment type, weight, days from today, mark or None)]
CURRENT = [
    ('SAMPLE-401', 'Compiler Design', 4, [('test', 15, -40, 8), ('assignment', 20, -25, 11), ('test', 25, 13, None)]),
    ('SAMPLE-402', 'Computer Graphics', 3, [('test', 10, -35, 9), ('assignment', 20, -20, 16), ('project', 20, 6, None)]),
    ('SAMPLE-403', 'Network Administration', 3, [('assignment', 20, -15, 17), ('assignment', 10, 2, None)]),
    ('SAMPLE-404', 'Machine Learning', 4, [('test', 30, -30, 23), ('assignment', 15, 6, None)]),
    ('SAMPLE-405', 'Final Project I', 3, []),
]


SAMPLE_DIFFICULTY = {'SAMPLE-401': 'hard', 'SAMPLE-402': 'medium', 'SAMPLE-403': 'hard', 'SAMPLE-404': 'easy', 'SAMPLE-405': 'medium'}


def ensure_periods():
    return {(y, s): AcademicPeriod.objects.get_or_create(
        academic_year=y, semester=s, defaults={'start_date': a, 'end_date': b, 'status': st,
                                               'add_drop_deadline': a + timedelta(days=14)})[0]
        for y, s, a, b, st in PERIODS}


def seed_cs_student(student, programme):
    """A fourth-year CS student with sample (student-reported) history, current courses, a plan and sample estimates."""
    now, today = timezone.now(), timezone.localdate()
    periods = ensure_periods()
    if SemesterResult.objects.filter(student=student).exists():
        return
    for (y, s, *_), (credits, gpa, cum) in zip(PERIODS[:6], HISTORY):
        SemesterResult.objects.create(student=student, academic_period=periods[(y, s)], credits_taken=credits,
                                      semester_gpa=D(gpa), cgpa=D(cum))

    # A sample curriculum: the five current courses plus filler courses, 142 credits in total.
    version = CurriculumVersion.objects.create(programme=programme, version_label='Sample curriculum',
                                               effective_year=2023, status='published')
    current = periods[('2026/27', 1)]
    offerings = {}
    for code, title, credits, assessments in CURRENT:
        course = Course.objects.create(course_code=code, title=title, credit_hours=credits)
        CurriculumCourse.objects.create(curriculum_version=version, course=course, year_level=4, semester=1,
                                        difficulty_label=SAMPLE_DIFFICULTY.get(code, 'medium'))  # fictional labels
        offering = CourseOffering.objects.create(course=course, academic_period=current, section='A')
        reg = StudentCourse.objects.create(student=student, course_offering=offering, course_status='in_progress', attempt_number=1)
        offerings[title] = (offering, reg)
        for a_type, weight, days, score in assessments:
            due = timezone.make_aware(timezone.datetime.combine(today + timedelta(days=days), timezone.datetime.min.time())) + timedelta(hours=9)
            AssessmentMark.objects.create(student_course=reg, assessment_type=a_type, weight=weight, mark=score, due_at=due)
    seed_history(student, version, periods, now)
    student.curriculum_version = version
    student.save(update_fields=['curriculum_version'])

    # Stored estimates, kept apart from the student's results. Fictional "sample-" model versions and a sample risk threshold,
    # for development only; the real threshold and model come from the team after training and evaluation.
    sem_model = PredictionModel.objects.create(task_type=PredictionModel.SEMESTER, learning_type='regression',
                                               target_definition='Sample only: semester GPA of the current semester.')
    course_model = PredictionModel.objects.create(task_type=PredictionModel.COURSE, learning_type='classification',
                                                  target_definition='Sample only: risk of a weak course outcome.')
    when = now - timedelta(days=8)
    for model, registration, gpa, prob, warn, indicators in [
        (sem_model, None, D('3.40'), None, False, [('prior_cgpa', 'lowers', D('0.2000'), False)]),
        (course_model, offerings['Compiler Design'][1], None, D('0.640'), True,
         [('scored_fraction', 'raises', D('0.3100'), False), ('prior_cgpa', 'lowers', D('0.1200'), False)]),
    ]:
        version_ = ModelVersion.objects.create(prediction_model=model, version_label='sample-0.1', algorithm='sample stub',
                                               feature_set='records_only', risk_threshold=D('0.500') if model is course_model else None,
                                               is_approved=True, trained_at=when, evaluation_summary={'note': 'fictional sample, not evaluated'})
        request = PredictionRequest.objects.create(model_version=version_, student=student, academic_period=current, student_course=registration,
                                                   input_snapshot={'note': 'sample'}, request_status='completed', requested_at=when)
        result = PredictionResult.objects.create(prediction_request=request, risk_class=('at_risk' if warn else None), risk_probability=prob,
                                                 predicted_gpa=gpa, is_early_warning=warn, created_at=when)
        for name, direction, size, external in indicators:
            RiskIndicator.objects.create(prediction_result=result, feature_name=name, direction=direction, contribution=size, is_external=external)

    plan = StudyPlan.objects.create(student=student, academic_period=current, title='Study plan')
    for title, course, minutes, status in [
        ('Review parsing tables', 'Compiler Design', 90, 'completed'),
        ('Practise shift-reduce exercises', 'Compiler Design', 60, 'not_started'),
        ('Prepare the shading slides', 'Computer Graphics', 120, 'in_progress'),
        ('Clean the assignment dataset', 'Machine Learning', 75, 'not_started'),
    ]:
        StudyPlanItem.objects.create(study_plan=plan, task=title, student_course=StudentCourse.objects.get(student=student, course_offering=offerings[course][0]),
                                     planned_start=timezone.now(), duration_minutes=minutes, item_status=status)
    # Sample external factors (ticked categories and one level). The first is not shared with lecturers.
    for period, categories, level, shared in [(current, ['work', 'internet_power'], 2, False), (periods[('2025/26', 2)], ['family'], 1, True)]:
        factor = ExternalFactor.objects.create(student=student, academic_period=period, impact_level=level, share_with_lecturer=shared)
        for category in categories:
            ExternalFactorCategory.objects.create(external_factor=factor, category=category)


# Credits of the three courses taken in each closed period. They add up to the semester credits above.
HISTORY_CREDITS = [[6, 6, 6], [6, 6, 6], [6, 6, 6], [6, 6, 6], [6, 6, 5], [6, 6, 5]]
OUTSTANDING_CREDITS = [10, 9]  # curriculum courses not taken yet: 106 + 17 + 19 = 142


def seed_history(student, version, periods, now):
    """Past courses with student-reported final grades, one failed attempt that is repeated, and sample prerequisites."""
    def take(course, period, attempt, letter, points, score):
        offering = CourseOffering.objects.create(course=course, academic_period=period, section='A')
        StudentCourse.objects.create(student=student, course_offering=offering, course_status='completed', attempt_number=attempt,
                                     final_grade=letter, grade_point=D(points))

    # A course failed in 2024/25 Semester I (an extra, not counted in that semester's credits), then taken again
    # and passed in 2025/26 Semester I. Both attempts stay in the history.
    repeated = Course.objects.create(course_code='SAMPLE-HR', title='Sample course (repeated)', credit_hours=6)
    CurriculumCourse.objects.create(curriculum_version=version, course=repeated, year_level=2, semester=1)
    take(repeated, periods[('2024/25', 1)], 1, 'F', '0.00', 38)
    for p_index, ((y, sem, *_), credits) in enumerate(zip(PERIODS[:6], HISTORY_CREDITS)):
        for k, credit in enumerate(credits):
            if p_index == 4 and k == 0:
                take(repeated, periods[(y, sem)], 2, 'B', '3.00', 71)
                continue
            course = Course.objects.create(course_code=f'SAMPLE-H{p_index + 1}{k + 1}',
                                           title=f'Sample course {p_index + 1}.{k + 1}', credit_hours=credit)
            CurriculumCourse.objects.create(curriculum_version=version, course=course,
                                            year_level=p_index // 2 + 1, semester=p_index % 2 + 1)
            take(course, periods[(y, sem)], 1, 'B', '3.00', 74)
    for i, credit in enumerate(OUTSTANDING_CREDITS, 1):
        course = Course.objects.create(course_code=f'SAMPLE-O{i}', title=f'Sample core course {i}', credit_hours=credit)
        CurriculumCourse.objects.create(curriculum_version=version, course=course, year_level=4, semester=2)
    compiler = Course.objects.get(course_code='SAMPLE-401')
    ml = Course.objects.get(course_code='SAMPLE-404')
    Prerequisite.objects.create(course=compiler, prerequisite_course=Course.objects.get(course_code='SAMPLE-H21'))
    Prerequisite.objects.create(course=ml, prerequisite_course=Course.objects.get(course_code='SAMPLE-H11'))


def seed_basic_student(student, programme):
    """A student outside the prediction department: student-reported records only."""
    timezone.now()
    periods = ensure_periods()
    if SemesterResult.objects.filter(student=student).exists():
        return
    SemesterResult.objects.create(student=student, academic_period=periods[('2025/26', 2)], credits_taken=17,
                                  semester_gpa=D('3.10'), cgpa=D('3.10'))
    version = CurriculumVersion.objects.create(programme=programme, version_label='Sample curriculum',
                                               effective_year=2023, status='published')
    student.curriculum_version = version
    student.save(update_fields=['curriculum_version'])
    course = Course.objects.get_or_create(course_code='SAMPLE-IT01', defaults={'title': 'Sample IT course', 'credit_hours': 3})[0]
    CurriculumCourse.objects.get_or_create(curriculum_version=version, course=course, defaults={'year_level': 1, 'semester': 1})
    offering = CourseOffering.objects.create(course=course, academic_period=periods[('2026/27', 1)], section='A')
    StudentCourse.objects.create(student=student, course_offering=offering, course_status='in_progress', attempt_number=1)

"""Fictional academic records for the development seed. Nothing here is real student data."""
from datetime import date, timedelta
from decimal import Decimal as D

from django.utils import timezone

from academic.models import (AcademicPeriod, Assessment, AssessmentResult, Course, CourseOffering, CourseResult,
                             CurriculumCourse, CurriculumVersion, Prerequisite, Registration, SemesterSummary, Student)
from accounts.models import SystemConfiguration
from planning.models import StudyPlan, StudyPlanItem
from predictions.models import ModelVersion, PredictionModel, PredictionResult, PredictionRun

PERIODS = [  # academic_year, semester, start, end, status
    ('2023/24', 'Semester I', date(2023, 9, 4), date(2024, 1, 20), 'closed'),
    ('2023/24', 'Semester II', date(2024, 2, 5), date(2024, 6, 20), 'closed'),
    ('2024/25', 'Semester I', date(2024, 9, 4), date(2025, 1, 20), 'closed'),
    ('2024/25', 'Semester II', date(2025, 2, 5), date(2025, 6, 20), 'closed'),
    ('2025/26', 'Semester I', date(2025, 9, 4), date(2026, 1, 20), 'closed'),
    ('2025/26', 'Semester II', date(2026, 2, 5), date(2026, 6, 20), 'closed'),
    ('2026/27', 'Semester I', date(2026, 9, 7), date(2027, 2, 12), 'open'),
]
# credits, semester GPA, cumulative GPA for the six closed periods
HISTORY = [(18, '3.12', '3.12'), (18, '3.28', '3.20'), (18, '3.05', '3.15'),
           (18, '3.41', '3.22'), (17, '3.36', '3.25'), (17, '3.52', '3.29')]
# code, title, credits, [(assessment title, weight, days from today or None, score or None)]
CURRENT = [
    ('SAMPLE-401', 'Compiler Design', 4, [('First test', 15, -40, 8), ('Assignment 1', 20, -25, 11), ('Second test', 25, 13, None)]),
    ('SAMPLE-402', 'Computer Graphics', 3, [('Quiz', 10, -35, 9), ('Lab 1', 20, -20, 16), ('Group presentation', 20, 6, None)]),
    ('SAMPLE-403', 'Network Administration', 3, [('Lab report 3', 20, -15, 17), ('Lab report 4', 10, 2, None)]),
    ('SAMPLE-404', 'Machine Learning', 4, [('Test 1', 30, -30, 23), ('Assignment 2', 15, 6, None)]),
    ('SAMPLE-405', 'Final Project I', 3, []),
]


def ensure_periods():
    return {(y, s): AcademicPeriod.objects.get_or_create(
        academic_year=y, semester=s, defaults={'start_date': a, 'end_date': b, 'status': st})[0]
        for y, s, a, b, st in PERIODS}


def seed_cs_student(student):
    """A fourth-year CS student with official history, current registrations, a plan and sample estimates."""
    now, today = timezone.now(), timezone.localdate()
    periods = ensure_periods()
    if SemesterSummary.objects.filter(student=student).exists():
        return
    for (y, s, *_), (credits, gpa, cum) in zip(PERIODS[:6], HISTORY):
        SemesterSummary.objects.create(student=student, academic_period=periods[(y, s)], semester_credits=credits,
                                       semester_gpa=D(gpa), cumulative_gpa=D(cum), source='official', calculated_at=now)

    # A sample curriculum: the five current courses plus filler courses, 142 credits in total.
    version = CurriculumVersion.objects.create(programme=student.programme, version_name='Sample curriculum',
                                               effective_from=date(2023, 9, 1))
    current = periods[('2026/27', 'Semester I')]
    offerings = {}
    for code, title, credits, assessments in CURRENT:
        course = Course.objects.create(course_code=code, course_title=title, credit_hours=credits, status='active')
        CurriculumCourse.objects.create(curriculum_version=version, course=course, requirement_type='core')
        offering = CourseOffering.objects.create(course=course, academic_period=current, section='A')
        reg = Registration.objects.create(student=student, offering=offering, registration_status='registered',
                                          attempt_number=1, registered_at=now)
        offerings[title] = (offering, reg)
        for a_title, weight, days, score in assessments:
            a = Assessment.objects.create(offering=offering, title=a_title, assessment_type='assessment',
                                          weight=weight, due_date=today + timedelta(days=days))
            if score is not None:
                AssessmentResult.objects.create(assessment=a, registration=reg, score=score, recorded_at=now)
    seed_history(student, version, periods, now)
    student.curriculum_version = version
    student.save(update_fields=['curriculum_version'])

    # Stored estimates, kept apart from official results. Fictional model, labelled as a sample.
    sem_model = PredictionModel.objects.create(task_type=PredictionModel.SEMESTER, status='active',
                                               target_definition='Sample only: semester GPA of the current semester.')
    course_model = PredictionModel.objects.create(task_type=PredictionModel.COURSE, status='active',
                                                  target_definition='Sample only: risk of a weak course outcome.')
    when = now - timedelta(days=8)
    for model, registration, value, warn, text in [
        (sem_model, None, D('3.4'), False, 'Sample estimate based on earlier semester results and first-test scores.'),
        (course_model, offerings['Compiler Design'][1], None, True,
         'Sample flag: 19 of the first 35 marks, below earlier results in programming courses.'),
    ]:
        version_ = ModelVersion.objects.create(prediction_model=model, version_label='sample-0.1', is_approved=True,
                                               training_data_reference='Fictional sample data',
                                               evaluation_summary={'note': 'fictional sample, not evaluated'})
        run = PredictionRun.objects.create(model_version=version_, student=student, academic_period=current,
                                           registration=registration, prediction_time=when, executed_at=when, status='completed')
        PredictionResult.objects.create(prediction_run=run, predicted_value=value, is_early_warning=warn,
                                        explanation_summary=text)

    plan = StudyPlan.objects.create(student=student, academic_period=current, title='My study plan', status='active')
    for title, course, minutes, status in [
        ('Review parsing tables', 'Compiler Design', 90, 'completed'),
        ('Practise shift-reduce exercises', 'Compiler Design', 60, 'not_started'),
        ('Prepare the shading slides', 'Computer Graphics', 120, 'in_progress'),
        ('Clean the assignment dataset', 'Machine Learning', 75, 'not_started'),
    ]:
        StudyPlanItem.objects.create(study_plan=plan, title=title, offering=offerings[course][0],
                                     estimated_minutes=minutes, completion_status=status)


# Credits of the three courses taken in each closed period. They add up to the semester credits above.
HISTORY_CREDITS = [[6, 6, 6], [6, 6, 6], [6, 6, 6], [6, 6, 6], [6, 6, 5], [6, 6, 5]]
OUTSTANDING_CREDITS = [10, 9]  # curriculum courses not taken yet: 106 + 17 + 19 = 142


def seed_history(student, version, periods, now):
    """Past courses with official final results, one failed attempt that is repeated, and sample prerequisites."""
    def take(course, period, attempt, letter, points, score):
        offering = CourseOffering.objects.create(course=course, academic_period=period, section='A')
        reg = Registration.objects.create(student=student, offering=offering, registration_status='completed',
                                          attempt_number=attempt, registered_at=now)
        CourseResult.objects.create(registration=reg, total_score=score, letter_grade=letter, grade_points=D(points),
                                    result_status=CourseResult.FINAL, finalized_at=now)

    # A course failed in 2024/25 Semester I (an extra, not counted in that semester's credits), then taken again
    # and passed in 2025/26 Semester I. Both attempts stay in the history.
    repeated = Course.objects.create(course_code='SAMPLE-HR', course_title='Sample course (repeated)',
                                     credit_hours=6, status='active')
    CurriculumCourse.objects.create(curriculum_version=version, course=repeated, requirement_type='core',
                                    recommended_year=2, recommended_semester=1)
    take(repeated, periods[('2024/25', 'Semester I')], 1, 'F', '0.00', 38)
    for p_index, ((y, sem, *_), credits) in enumerate(zip(PERIODS[:6], HISTORY_CREDITS)):
        for k, credit in enumerate(credits):
            if p_index == 4 and k == 0:
                take(repeated, periods[(y, sem)], 2, 'B', '3.00', 71)
                continue
            course = Course.objects.create(course_code=f'SAMPLE-H{p_index + 1}{k + 1}', status='active',
                                           course_title=f'Sample course {p_index + 1}.{k + 1}', credit_hours=credit)
            CurriculumCourse.objects.create(curriculum_version=version, course=course, requirement_type='core',
                                            recommended_year=p_index // 2 + 1, recommended_semester=p_index % 2 + 1)
            take(course, periods[(y, sem)], 1, 'B', '3.00', 74)
    for i, credit in enumerate(OUTSTANDING_CREDITS, 1):
        course = Course.objects.create(course_code=f'SAMPLE-O{i}', course_title=f'Sample core course {i}',
                                       credit_hours=credit, status='active')
        CurriculumCourse.objects.create(curriculum_version=version, course=course, requirement_type='core',
                                        recommended_year=4, recommended_semester=2)
    compiler = Course.objects.get(course_code='SAMPLE-401')
    ml = Course.objects.get(course_code='SAMPLE-404')
    Prerequisite.objects.create(course=compiler, prerequisite_course=Course.objects.get(course_code='SAMPLE-H21'),
                                prerequisite_type='required', is_verified=True)
    Prerequisite.objects.create(course=ml, prerequisite_course=Course.objects.get(course_code='SAMPLE-H11'),
                                prerequisite_type='required', is_verified=False)  # shown to nobody until verified
    # Sample value for local development only. The real rule must come from the approved grading scale.
    SystemConfiguration.objects.get_or_create(configuration_key=SystemConfiguration.PASS_GRADE_POINTS,
                                              defaults={'configuration_value': '1.00'})


def seed_basic_student(student):
    """A student outside the advanced-feature departments: official records only."""
    now = timezone.now()
    periods = ensure_periods()
    if SemesterSummary.objects.filter(student=student).exists():
        return
    SemesterSummary.objects.create(student=student, academic_period=periods[('2025/26', 'Semester II')],
                                   semester_credits=17, semester_gpa=D('3.10'), cumulative_gpa=D('3.10'),
                                   source='official', calculated_at=now)
    course = Course.objects.get_or_create(course_code='SAMPLE-IT01', defaults={
        'course_title': 'Sample IT course', 'credit_hours': 3, 'status': 'active'})[0]
    offering = CourseOffering.objects.create(course=course, academic_period=periods[('2026/27', 'Semester I')], section='A')
    Registration.objects.create(student=student, offering=offering, registration_status='registered',
                                attempt_number=1, registered_at=now)

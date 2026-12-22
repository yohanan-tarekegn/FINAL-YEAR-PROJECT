import os
import secrets

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from academic.models import Department, Programme, Student
from ._sample_data import seed_basic_student, seed_cs_student
from accounts.models import Role, User
from accounts.services import create_account

# Fictional people and placeholder programmes. No real student or staff data.
DEPARTMENTS = [('CS', 'Computer Science'), ('IT', 'Information Technology'), ('IS', 'Information Systems')]
PROGRAMMES = [('SAMPLE-CS', 'Sample programme (CS)', 'CS'), ('SAMPLE-IT', 'Sample programme (IT)', 'IT'),
              ('SAMPLE-IS', 'Sample programme (IS)', 'IS')]
# username, full name, role, staff_type, department code
ACCOUNTS = [
    ('selam.b', 'Selam Bekele', Role.STUDENT, None, 'CS'),
    ('yonas.g', 'Yonas Girma', Role.STUDENT, None, 'IT'),
    ('mulu.t', 'Mulu Tadesse', Role.LECTURER, 'Lecturer', 'CS'),
    ('hana.g', 'Hana Girma', Role.ADVISOR, 'Academic Advisor', 'CS'),
    ('abel.k', 'Abel Kebede', Role.HEAD, 'Department Head', 'CS'),
    ('dawit.a', 'Dawit Alemu', Role.ADMIN, 'System Administrator', None),
    ('rahel.m', 'Rahel Mekonnen', Role.PLACEMENT, 'Placement Personnel', None),
]


class Command(BaseCommand):
    help = 'Create one fictional test account per role (development only).'

    def add_arguments(self, parser):
        parser.add_argument('--password', help='Password for all test accounts. Default: $SEED_TEST_PASSWORD, else random.')

    def handle(self, *args, **opts):
        if not settings.DEBUG:
            raise CommandError('Refusing to create test accounts when DEBUG is off.')
        password = opts['password'] or os.environ.get('SEED_TEST_PASSWORD')
        generated = password is None
        if generated:
            password = secrets.token_urlsafe(12)

        depts = {c: Department.objects.get_or_create(department_code=c, defaults={'department_name': n})[0]
                 for c, n in DEPARTMENTS}
        progs = {d: Programme.objects.get_or_create(
            programme_code=c, department=depts[d], defaults={'programme_name': n})[0] for c, n, d in PROGRAMMES}

        created = 0
        students_made = Student.objects.count()
        for username, full_name, role_name, staff_type, dept in ACCOUNTS:
            user = User.objects.filter(username=username).first()
            if user is None:
                data = {'username': username, 'full_name': full_name, 'email': f'{username}@example.test',
                        'password': password, 'role': role_name}
                if role_name == Role.STUDENT:
                    students_made += 1
                    data.update(student_number=f'SAMPLE-{students_made:04d}', admission_year=2023, programme_code=progs[dept].programme_code)
                else:
                    data.update(staff_number=f'SAMPLE-S-{username}', department_code=dept)
                create_account(None, data)  # same code path as the administrator endpoint
                created += 1
            elif not generated:
                user.set_password(password)
                user.save()

        for username, seed in [('selam.b', seed_cs_student), ('yonas.g', seed_basic_student)]:
            seed(Student.objects.get(user__username=username))

        from datetime import date, timedelta
        from django.utils import timezone
        # The sample lecturer teaches this semester's sample courses (so the lecturer workspace has data).
        from academic.models import CourseOffering, Staff
        CourseOffering.objects.filter(academic_period__status='open', instructor_staff__isnull=True).update(
            instructor_staff=Staff.objects.get(user__username='mulu.t'))

        # A fictional placement cycle. The Stage One policy is marked verified so the flow can be tried; Stage Two is left unverified.
        from placement.models import (AcademicField, EligibilityPolicy, EngineeringProgrammeOption, PlacementCycle, PolicyVersion,
                                      StudentFieldSelection)
        if not PlacementCycle.objects.exists():
            cycle = PlacementCycle.objects.create(cycle_name='Sample selection cycle', academic_year='2026/27', status='open')
            fields = [AcademicField.objects.create(placement_cycle=cycle, field_code=c, field_name=n, description=d, is_pre_engineering=pe)
                      for c, n, d, pe in [('SAMPLE-F1', 'Sample Field: Computing', 'Sample requirement text for a computing field.', False),
                                          ('SAMPLE-F2', 'Sample Field: Natural Sciences', 'Sample requirement text.', False),
                                          ('SAMPLE-PE', 'Sample Field: Pre-Engineering', 'Sample requirement text for Pre-Engineering.', True)]]
            for c, n in [('SAMPLE-E1', 'Sample Engineering Programme A'), ('SAMPLE-E2', 'Sample Engineering Programme B')]:
                EngineeringProgrammeOption.objects.create(placement_cycle=cycle, programme_code=c, programme_name=n, description='Sample requirement text.')
            for stage, verified in [(EligibilityPolicy.ONE, True), (EligibilityPolicy.TWO, False)]:
                policy = EligibilityPolicy.objects.create(policy_name=f'Sample {stage.replace("_", " ")} policy (fictional)', stage=stage,
                                                          description='Fictional sample policy text. Replace with the approved policy.')
                PolicyVersion.objects.create(eligibility_policy=policy, placement_cycle=cycle, version_number=1, effective_from=date(2026, 1, 1),
                                             verification_status='verified' if verified else 'unverified', policy_document_reference='SAMPLE-DOC-1')
            StudentFieldSelection.objects.create(student=Student.objects.get(user__username='yonas.g'), placement_cycle=cycle, field=fields[2],
                                                 source_reference='SAMPLE', recorded_at=timezone.now())

        # A fictional weekly timetable for the sample CS student's courses, with one deliberate overlap and one exam clash.
        from datetime import datetime, time, timedelta as td
        from academic.models import TimetableEvent
        if not TimetableEvent.objects.exists():
            monday = date.today() + td(days=(7 - date.today().weekday()) % 7 or 7)
            slots = {'SAMPLE-401': [('lecture', 0, 8, 10), ('examination', 30, 9, 12)], 'SAMPLE-402': [('lecture', 0, 9, 11)],
                     'SAMPLE-403': [('lecture', 1, 8, 10), ('examination', 30, 11, 13)], 'SAMPLE-404': [('lab', 2, 14, 17)],
                     'SAMPLE-405': [('lecture', 3, 10, 12)]}
            for code, events in slots.items():
                offering = CourseOffering.objects.filter(course__course_code=code, academic_period__status='open').first()
                for kind, day, h1, h2 in events:
                    day_date = monday + td(days=day)
                    TimetableEvent.objects.create(
                        offering=offering, event_type=kind, location='Sample room',
                        start_datetime=timezone.make_aware(datetime.combine(day_date, time(h1))),
                        end_datetime=timezone.make_aware(datetime.combine(day_date, time(h2))))

        # The sample advisor advises the sample CS student, with one sample session and recommendation.
        from academic.models import Staff
        from advising.models import AdvisingRecommendation, AdvisingSession, AdvisorAssignment
        student, advisor = Student.objects.get(user__username='selam.b'), Staff.objects.get(user__username='hana.g')
        if not AdvisorAssignment.objects.filter(student=student).exists():
            AdvisorAssignment.objects.create(student=student, advisor_staff=advisor, assigned_from=date(2023, 9, 1))
            session = AdvisingSession.objects.create(student=student, advisor_staff=advisor, summary='Sample session: reviewed the course load.',
                                                     session_datetime=timezone.now() - timedelta(days=14))
            AdvisingRecommendation.objects.create(student=student, advising_session=session, recommendation_type='workload',
                                                  recommendation_text='Sample advice: keep the weekly lab time free.', created_at=timezone.now())

        self.stdout.write(f'{created} new, {len(ACCOUNTS) - created} existing test accounts.')
        self.stdout.write('Usernames: ' + ', '.join(a[0] for a in ACCOUNTS))
        if generated and created:
            self.stdout.write(f'Generated password (development only): {password}')

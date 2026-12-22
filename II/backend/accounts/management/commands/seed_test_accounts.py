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

        # The sample lecturer teaches this semester's sample courses (so the lecturer workspace has data).
        from academic.models import CourseOffering, Staff
        CourseOffering.objects.filter(academic_period__status='open', instructor_staff__isnull=True).update(
            instructor_staff=Staff.objects.get(user__username='mulu.t'))

        # The sample advisor advises the sample CS student, with one sample session and recommendation.
        from datetime import date, timedelta
        from django.utils import timezone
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

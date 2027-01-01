import os
import secrets

from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError

from academic.models import Department, Programme, Student
from ._sample_data import seed_basic_student, seed_cs_student
from accounts.models import AccountStatus, Role, User
from accounts.services import create_staff_account, create_student_account

# Fictional people and placeholder programmes. No real student or staff data.
PROGRAMMES = [('SAMPLE-CS', 'Sample programme (CS)', 'CS'), ('SAMPLE-IT', 'Sample programme (IT)', 'IT'),
              ('SAMPLE-IS', 'Sample programme (IS)', 'IS')]
# email, full name, role, department code. All addresses end in .test, which can never be a real mailbox.
ACCOUNTS = [
    ('selam.b@example.test', 'Selam Bekele', Role.STUDENT, 'CS'),
    ('yonas.g@example.test', 'Yonas Girma', Role.STUDENT, 'IT'),
    ('mulu.t@example.test', 'Mulu Tadesse', Role.LECTURER, 'CS'),
    ('abel.k@example.test', 'Abel Kebede', Role.HEAD, 'CS'),
    ('rahel.m@example.test', 'Rahel Mekonnen', Role.REGISTRAR, None),
]


class Command(BaseCommand):
    help = 'Create one fictional test account per role (development only). Marked "Sample data" in the app.'

    def add_arguments(self, parser):
        parser.add_argument('--password', help='Password for all test accounts. Default: $SEED_TEST_PASSWORD, else random.')

    def handle(self, *args, **opts):
        if not settings.DEBUG:
            raise CommandError('Refusing to create test accounts when DEBUG is off.')
        password = opts['password'] or os.environ.get('SEED_TEST_PASSWORD')
        generated = password is None
        if generated:
            password = secrets.token_urlsafe(12)

        call_command('setup_academic_structure', verbosity=0)
        depts = {d.code: d for d in Department.objects.all()}
        progs = {d: Programme.objects.get_or_create(department=depts[d], name=n)[0] for _, n, d in PROGRAMMES}

        created = 0
        students_made = Student.objects.count()
        for email, full_name, role_name, dept in ACCOUNTS:
            user = User.objects.filter(email=email).first()
            if user is None:
                if role_name == Role.STUDENT:
                    students_made += 1
                    user = create_student_account(email, full_name, password, f'SAMPLE-{students_made:04d}', 2023,
                                                  Student.PROGRAMME, status=AccountStatus.ACTIVE)
                else:
                    create_staff_account(email, full_name, role_name, password=password, department_code=dept,
                                         actor=None)
                created += 1
            elif not generated:
                user.set_password(password)
                user.save()

        for email, seed, dept in [('selam.b@example.test', seed_cs_student, 'CS'), ('yonas.g@example.test', seed_basic_student, 'IT')]:
            seed(Student.objects.get(user__email=email), progs[dept])

        # The sample lecturer teaches this semester's sample courses (in v9 the published class timetable creates this link).
        from academic.models import CourseOffering, LecturerAssignment, Staff
        lecturer = Staff.objects.get(user__email='mulu.t@example.test')
        for offering in CourseOffering.objects.filter(academic_period__status='published', lecturer_assignments__isnull=True):
            LecturerAssignment.objects.create(course_offering=offering, staff=lecturer)

        # A fictional weekly timetable for the sample CS student's courses, with one deliberate overlap and one exam clash.
        # Phase 2 replaces this with a schedule published by the registrar.
        from datetime import date, datetime, time, timedelta as td
        from django.utils import timezone
        from academic.models import ScheduleEvent
        if not ScheduleEvent.objects.exists():
            monday = date.today() + td(days=(7 - date.today().weekday()) % 7 or 7)
            slots = {'SAMPLE-401': [('lecture', 0, 8, 10), ('examination', 30, 9, 12)], 'SAMPLE-402': [('lecture', 0, 9, 11)],
                     'SAMPLE-403': [('lecture', 1, 8, 10), ('examination', 30, 11, 13)], 'SAMPLE-404': [('lab', 2, 14, 17)],
                     'SAMPLE-405': [('lecture', 3, 10, 12)]}
            for code, events in slots.items():
                offering = CourseOffering.objects.filter(course__course_code=code, academic_period__status='published').first()
                for kind, day, h1, h2 in events:
                    day_date = monday + td(days=day)
                    ScheduleEvent.objects.create(
                        academic_period=offering.academic_period, course_offering=offering, title=f'{code} {kind}',
                        event_type='examination' if kind == 'examination' else 'class', room='Sample room',
                        lecturer_email='mulu.t@example.test' if kind != 'examination' else '',
                        starts_at=timezone.make_aware(datetime.combine(day_date, time(h1))),
                        ends_at=timezone.make_aware(datetime.combine(day_date, time(h2))))

        from selection.loader import load_sample
        load_sample()  # fictional fields and departments, labelled Sample data

        self.stdout.write(f'{created} new, {len(ACCOUNTS) - created} existing test accounts.')
        self.stdout.write('Emails: ' + ', '.join(a[0] for a in ACCOUNTS))
        if generated and created:
            self.stdout.write(f'Generated password (development only): {password}')

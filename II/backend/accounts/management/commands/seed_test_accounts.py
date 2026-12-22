import os
import secrets

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from academic.models import Department, Programme, Staff, Student
from accounts.models import Role, User, UserRole

# Fictional people and placeholder programmes. No real student or staff data.
DEPARTMENTS = [('CS', 'Computer Science'), ('IT', 'Information Technology'), ('IS', 'Information Systems')]
PROGRAMMES = [('SAMPLE-CS', 'Sample programme (CS)', 'CS'), ('SAMPLE-IT', 'Sample programme (IT)', 'IT'),
              ('SAMPLE-IS', 'Sample programme (IS)', 'IS')]
# username, full name, role, staff_type, department code
ACCOUNTS = [
    ('selam.b', 'Selam Bekele', Role.STUDENT, None, 'CS'),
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
        for username, full_name, role_name, staff_type, dept in ACCOUNTS:
            user, is_new = User.objects.get_or_create(
                username=username, defaults={'full_name': full_name, 'email': f'{username}@example.test'})
            if is_new or not generated:
                user.set_password(password)
                user.save()
            created += is_new
            UserRole.objects.get_or_create(user=user, role=Role.objects.get(role_name=role_name))
            if role_name == Role.STUDENT:
                Student.objects.get_or_create(user=user, defaults={
                    'student_number': 'SAMPLE-0001', 'admission_year': 2023,
                    'academic_status': 'Active', 'programme': progs[dept]})
            else:
                Staff.objects.get_or_create(user=user, defaults={
                    'staff_number': f'SAMPLE-S-{username}', 'staff_type': staff_type,
                    'department': depts[dept] if dept else None})

        self.stdout.write(f'{created} new, {len(ACCOUNTS) - created} existing test accounts.')
        self.stdout.write('Usernames: ' + ', '.join(a[0] for a in ACCOUNTS))
        if generated and created:
            self.stdout.write(f'Generated password (development only): {password}')

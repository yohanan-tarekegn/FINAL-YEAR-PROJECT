import getpass

from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError

from academic.models import Department
from accounts.models import Role, User
from accounts.services import DEPARTMENT_ROLES, STAFF_TYPES, create_staff_account


class Command(BaseCommand):
    help = ('Create a staff account at setup: a registrar, a lecturer or a department head (FR-01). Staff do not register '
            'themselves. Run it from the server shell; it works in production and needs no DEBUG.')

    def add_arguments(self, parser):
        parser.add_argument('--email', required=True)
        parser.add_argument('--full-name', required=True)
        parser.add_argument('--role', required=True, choices=sorted(STAFF_TYPES))
        parser.add_argument('--department', help='Department code (CS, IT or IS). Required for lecturer and head.')
        parser.add_argument('--password', help='Optional. If omitted you are asked for one (it is not shown). '
                                               'Prefer the prompt: a password on the command line stays in shell history.')

    def handle(self, *args, **o):
        email = o['email'].strip().lower()
        if User.objects.filter(email=email).exists():
            raise CommandError('An account with this email address already exists.')
        if o['role'] in DEPARTMENT_ROLES and not Department.objects.filter(department_code=o['department']).exists():
            raise CommandError('Give an existing --department code (run the seed or add the department first).')
        password = o['password'] or getpass.getpass('Password: ')
        try:
            validate_password(password, User(email=email, full_name=o['full_name']))
        except ValidationError as e:
            raise CommandError(' '.join(e.messages))
        user = create_staff_account(email, o['full_name'], o['role'], password=password, department_code=o['department'])
        self.stdout.write(self.style.SUCCESS(f'Created {o["role"]} account for {user.email}.'))

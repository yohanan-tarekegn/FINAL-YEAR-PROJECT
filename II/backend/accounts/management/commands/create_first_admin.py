"""Creates the first System Administrator on a new deployment. Works only while no administrator exists. The password is
typed at a hidden prompt (or read from an environment variable named with --password-env), never passed on the command line."""
import getpass
import os

from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError

from accounts.models import AccountStatus, Role, User
from accounts.services import create_account


class Command(BaseCommand):
    help = 'Create the first System Administrator account (only when none exists).'

    def add_arguments(self, parser):
        parser.add_argument('--username', required=True)
        parser.add_argument('--email', required=True)
        parser.add_argument('--full-name', required=True)
        parser.add_argument('--staff-number', default='ADMIN-1')
        parser.add_argument('--password-env', help='Name of an environment variable holding the password. Omit to be asked.')

    def handle(self, *args, **o):
        if User.objects.filter(account_status=AccountStatus.ACTIVE, role_assignments__role__role_name=Role.ADMIN).exists():
            raise CommandError('An administrator already exists. Create further accounts from the website.')
        password = os.environ.get(o['password_env'], '') if o['password_env'] else getpass.getpass('Password: ')
        if not o['password_env'] and getpass.getpass('Password again: ') != password:
            raise CommandError('The passwords are not the same.')
        try:
            validate_password(password)
        except ValidationError as e:
            raise CommandError(' '.join(e.messages))
        if User.objects.filter(username=o['username']).exists() or User.objects.filter(email__iexact=o['email']).exists():
            raise CommandError('That username or email is already in use.')
        create_account(None, {'username': o['username'], 'email': o['email'], 'full_name': o['full_name'], 'password': password,
                              'role': Role.ADMIN, 'staff_number': o['staff_number'], 'department_code': None})
        self.stdout.write(self.style.SUCCESS(f'Administrator {o["username"]} created. Sign in and create the other accounts.'))

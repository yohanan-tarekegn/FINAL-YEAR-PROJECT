from io import StringIO

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import Client, TestCase, override_settings

from academic.models import Staff, Student
from accounts.models import User


@override_settings(DEBUG=True)
class SeedTests(TestCase):
    def run_seed(self, *args):
        out = StringIO()
        call_command('seed_test_accounts', *args, stdout=out)
        return out.getvalue()

    def test_creates_one_account_per_role_and_can_log_in(self):
        self.run_seed('--password', 'seed-test-Passw0rd')
        roles = {u.username: u.role_name for u in User.objects.all()}
        self.assertEqual(sorted(roles.values()), sorted(['student', 'student', 'lecturer', 'advisor', 'head', 'admin', 'placement']))
        self.assertEqual(Student.objects.count(), 2)
        self.assertEqual(Staff.objects.count(), 5)
        client = Client()
        for username, role in roles.items():
            res = client.post('/api/v1/auth/login/', {'username': username, 'password': 'seed-test-Passw0rd'},
                              content_type='application/json')
            self.assertEqual((res.status_code, res.json()['role']), (200, role))

    def test_idempotent(self):
        self.run_seed('--password', 'seed-test-Passw0rd')
        self.run_seed('--password', 'seed-test-Passw0rd')
        self.assertEqual(User.objects.count(), 7)
        self.assertEqual(Student.objects.count(), 2)

    def test_generated_password_printed_once(self):
        self.assertIn('Generated password', self.run_seed())
        self.assertNotIn('Generated password', self.run_seed())

    @override_settings(DEBUG=False)
    def test_refuses_when_debug_off(self):
        with self.assertRaises(CommandError):
            self.run_seed()

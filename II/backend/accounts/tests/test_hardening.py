import re
import uuid

from django.core import mail
from django.core.cache import cache
from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.urls import URLPattern, URLResolver, get_resolver

from accounts.models import AuditLog, User
from accounts.tests.helpers import PASSWORD

NEW = 'A-Brand-New-Passphrase-77'
PUBLIC = ('api/v1/auth/csrf/', 'api/v1/auth/login/', 'api/v1/auth/password-reset/', 'api/v1/auth/password-reset/confirm/',
          'api/v1/auth/registration-notice/', 'api/v1/auth/register/', 'api/v1/auth/verify-email/', 'api/v1/auth/resend-verification/')


def walk(resolver, prefix=''):
    for p in resolver.url_patterns:
        part = str(p.pattern)
        if isinstance(p, URLResolver):
            yield from walk(p, prefix + part)
        elif isinstance(p, URLPattern):
            yield prefix + part


def concrete(route):
    route = re.sub(r'<uuid:\w+>', str(uuid.uuid4()), route)
    route = re.sub(r'<\w+:\w+>', 'x', route)
    route = re.sub(r'\(\?P<\w+>[^)]*\)', 'x', route)
    return '/' + route.replace('^', '').replace('$', '').replace('\\.', '.')


@override_settings(DEBUG=True)
class HardeningTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)

    def setUp(self):
        cache.clear()  # rate limits live in the cache and must not leak between tests
        self.addCleanup(cache.clear)

    def fresh(self):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        return c

    def post(self, c, url, data):
        return c.post(url, data, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def login(self, u, pw=PASSWORD):
        c = self.fresh()
        return c, self.post(c, '/api/v1/auth/login/', {'email': u + '@example.test', 'password': pw})

    # --- every API route needs a signed-in user ---
    def test_every_route_rejects_anonymous_callers(self):
        routes = [r for r in walk(get_resolver()) if r.startswith('api/v1/')]
        self.assertGreater(len(routes), 20)
        checked = 0
        for route in routes:
            if route in PUBLIC or '.(?P<format>' in route or '\\.(?P' in route:
                continue
            url = concrete(route)
            c = Client()
            for method in ('get', 'post', 'patch', 'put', 'delete'):
                res = getattr(c, method)(url, {}, content_type='application/json') if method != 'get' else c.get(url)
                self.assertIn(res.status_code, (401, 403, 404, 405), f'{method.upper()} {url} answered {res.status_code} to an anonymous caller')
                checked += 1
        self.assertGreater(checked, 60)

    # --- password reset ---
    def test_reset_by_email_changes_the_password_once(self):
        c = self.fresh()
        res = self.post(c, '/api/v1/auth/password-reset/', {'email': User.objects.get(email='selam.b@example.test').email})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(mail.outbox), 1)
        link = re.search(r'reset-password\?uid=([^&\s]+)&token=([^\s]+)', mail.outbox[0].body)
        uid, token = link.groups()
        self.assertNotIn(PASSWORD, mail.outbox[0].body)
        weak = self.post(c, '/api/v1/auth/password-reset/confirm/', {'uid': uid, 'token': token, 'password': '12345678'})
        self.assertEqual(weak.status_code, 400)
        ok = self.post(c, '/api/v1/auth/password-reset/confirm/', {'uid': uid, 'token': token, 'password': NEW})
        self.assertEqual(ok.status_code, 200)
        self.assertEqual(self.login('selam.b')[1].status_code, 401)  # the old password is gone
        self.assertEqual(self.login('selam.b', NEW)[1].status_code, 200)
        again = self.post(c, '/api/v1/auth/password-reset/confirm/', {'uid': uid, 'token': token, 'password': NEW + 'x'})
        self.assertEqual(again.status_code, 400)  # the link works once
        self.assertTrue(AuditLog.objects.filter(action='password_changed').exists())
        self.assertNotIn(NEW, str(list(AuditLog.objects.values())))

    def test_request_answers_the_same_for_unknown_and_inactive_accounts(self):
        c = self.fresh()
        known = self.post(c, '/api/v1/auth/password-reset/', {'email': 'nobody@example.org'}).json()
        User.objects.filter(email='yonas.g@example.test').update(account_status='suspended')
        inactive = self.post(c, '/api/v1/auth/password-reset/', {'email': User.objects.get(email='yonas.g@example.test').email}).json()
        self.assertEqual(known, inactive)
        self.assertEqual(len(mail.outbox), 0)
        self.assertEqual(self.post(c, '/api/v1/auth/password-reset/', {'email': 'not-an-email'}).status_code, 400)

    def test_bad_links_and_rate_limit(self):
        c = self.fresh()
        for body in [{'uid': 'zz', 'token': 'x', 'password': NEW}, {'uid': '', 'token': '', 'password': ''}, {'uid': 'MQ', 'token': 'bad-token', 'password': NEW}]:
            self.assertEqual(self.post(c, '/api/v1/auth/password-reset/confirm/', body).status_code, 400)
        email = User.objects.get(email='selam.b@example.test').email
        codes = [self.post(c, '/api/v1/auth/password-reset/', {'email': email}).status_code for _ in range(7)]
        self.assertEqual(codes[:5], [200] * 5)
        self.assertEqual(codes[5:], [429, 429])
        self.assertEqual(len(mail.outbox), 5)

    def test_reset_needs_csrf_token(self):
        res = Client(enforce_csrf_checks=True).post('/api/v1/auth/password-reset/', {'email': 'a@b.co'}, content_type='application/json')
        self.assertEqual(res.status_code, 403)

    def test_expired_token_is_refused(self):
        c = self.fresh()
        self.post(c, '/api/v1/auth/password-reset/', {'email': User.objects.get(email='selam.b@example.test').email})
        uid, token = re.search(r'uid=([^&\s]+)&token=([^\s]+)', mail.outbox[0].body).groups()
        with self.settings(PASSWORD_RESET_TIMEOUT=-1):
            self.assertEqual(self.post(c, '/api/v1/auth/password-reset/confirm/', {'uid': uid, 'token': token, 'password': NEW}).status_code, 400)

    def test_successful_reset_clears_a_login_lockout(self):
        for _ in range(5):
            self.login('selam.b', 'wrong-password-1')
        self.assertEqual(self.login('selam.b')[1].status_code, 429)
        c = self.fresh()
        self.post(c, '/api/v1/auth/password-reset/', {'email': User.objects.get(email='selam.b@example.test').email})
        uid, token = re.search(r'uid=([^&\s]+)&token=([^\s]+)', mail.outbox[0].body).groups()
        self.post(c, '/api/v1/auth/password-reset/confirm/', {'uid': uid, 'token': token, 'password': NEW})
        self.assertEqual(self.login('selam.b', NEW)[1].status_code, 200)

    # --- headers and sessions ---
    def test_security_headers(self):
        res = Client().get('/api/v1/auth/csrf/')
        self.assertEqual(res['X-Frame-Options'], 'DENY')
        self.assertEqual(res['X-Content-Type-Options'], 'nosniff')
        self.assertEqual(res['Referrer-Policy'], 'same-origin')

    def test_password_change_ends_other_sessions(self):
        c, res = self.login('selam.b')
        self.assertEqual(c.get('/api/v1/auth/me/').status_code, 200)
        user = User.objects.get(email='selam.b@example.test')
        user.set_password(NEW)
        user.save()
        self.assertEqual(c.get('/api/v1/auth/me/').status_code, 401)


class CreateStaffTests(TestCase):
    PW = NEW

    def run_cmd(self, *args):
        from io import StringIO
        out = StringIO()
        call_command('create_staff', *args, '--password', self.PW, stdout=out)
        return out.getvalue()

    def setUp(self):
        from academic.models import Department
        Department.objects.create(code='CS', name='Computer Science')

    def test_creates_a_registrar_who_can_log_in(self):
        self.assertIn('Created registrar', self.run_cmd('--email', 'Reg@Example.test', '--full-name', 'Test Registrar', '--role', 'registrar'))
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        res = c.post('/api/v1/auth/login/', {'email': 'reg@example.test', 'password': NEW}, content_type='application/json',
                     HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        self.assertEqual((res.status_code, res.json()['role']), (200, 'registrar'))

    def test_lecturer_and_head_need_a_department(self):
        from django.core.management.base import CommandError
        with self.assertRaises(CommandError):
            self.run_cmd('--email', 'l@example.test', '--full-name', 'L', '--role', 'lecturer')
        self.run_cmd('--email', 'l@example.test', '--full-name', 'L', '--role', 'lecturer', '--department', 'CS')
        self.assertEqual(User.objects.get(email='l@example.test').staff_profile.department.code, 'CS')

    def test_old_roles_are_not_accepted(self):
        from django.core.management.base import CommandError
        for role in ('admin', 'advisor', 'placement'):
            with self.assertRaises(CommandError):
                self.run_cmd('--email', f'{role}@example.test', '--full-name', 'X', '--role', role)

    def test_rejects_weak_password_and_duplicate_email(self):
        from django.core.management.base import CommandError
        self.PW = '12345678'
        with self.assertRaises(CommandError):
            self.run_cmd('--email', 'w@example.test', '--full-name', 'W', '--role', 'registrar')
        self.assertFalse(User.objects.filter(email='w@example.test').exists())
        self.PW = NEW
        self.run_cmd('--email', 'w@example.test', '--full-name', 'W', '--role', 'registrar')
        with self.assertRaises(CommandError):
            self.run_cmd('--email', 'w@example.test', '--full-name', 'W', '--role', 'registrar')


class AcademicRulesTests(TestCase):
    def test_rules_come_from_settings_and_are_not_configured_when_missing(self):
        from decimal import Decimal
        from accounts import academic_rules as r
        with override_settings(ACADEMIC_RULES={'minimum_pass_grade_points': Decimal('1.5')}):
            self.assertEqual(r.pass_threshold(), Decimal('1.5'))
            self.assertIsNone(r.workload_max_credits())
            self.assertIsNone(r.deadline_rule())
        with override_settings(ACADEMIC_RULES={'deadline_window_days': 7}):
            self.assertIsNone(r.deadline_rule())  # both halves are needed
        with override_settings(ACADEMIC_RULES={'deadline_window_days': 7, 'deadline_window_max': 3}):
            self.assertEqual(r.deadline_rule(), (7, 3))

    def test_bad_environment_value_stops_start_up(self):
        import importlib, os
        from unittest import mock
        from config.settings import base
        with mock.patch.dict(os.environ, {'WORKLOAD_MAX_CREDITS': 'many'}):
            with self.assertRaises(ValueError):
                importlib.reload(base)
        importlib.reload(base)

    def test_migration_refuses_to_drop_values_the_settings_do_not_have(self):
        import importlib
        from decimal import Decimal
        from types import SimpleNamespace
        m = importlib.import_module('accounts.migrations.0007_drop_systemconfiguration')
        rows = [SimpleNamespace(configuration_key='minimum_pass_grade_points', configuration_value='1.00'),
                SimpleNamespace(configuration_key='workload_max_credits', configuration_value='18')]
        apps = SimpleNamespace(get_model=lambda *a: SimpleNamespace(objects=SimpleNamespace(all=lambda: rows)))
        with override_settings(ACADEMIC_RULES={'minimum_pass_grade_points': Decimal('1.00'), 'workload_max_credits': None}):
            with self.assertRaises(RuntimeError) as e:
                m.check_values_are_in_settings(apps, None)
        self.assertIn('WORKLOAD_MAX_CREDITS=18', str(e.exception))
        self.assertNotIn('MINIMUM_PASS', str(e.exception))
        with override_settings(ACADEMIC_RULES={'minimum_pass_grade_points': Decimal('1.00'), 'workload_max_credits': Decimal('18.0')}):
            m.check_values_are_in_settings(apps, None)  # all values already in settings: nothing to stop

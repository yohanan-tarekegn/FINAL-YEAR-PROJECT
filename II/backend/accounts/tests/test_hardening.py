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
PUBLIC = ('api/v1/auth/csrf/', 'api/v1/auth/login/', 'api/v1/auth/password-reset/', 'api/v1/auth/password-reset/confirm/')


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
        return c, self.post(c, '/api/v1/auth/login/', {'username': u, 'password': pw})

    # --- every API route needs a signed-in user ---
    def test_every_route_rejects_anonymous_callers(self):
        routes = [r for r in walk(get_resolver()) if r.startswith('api/v1/')]
        self.assertGreater(len(routes), 80)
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
        self.assertGreater(checked, 400)

    # --- password reset ---
    def test_reset_by_email_changes_the_password_once(self):
        c = self.fresh()
        res = self.post(c, '/api/v1/auth/password-reset/', {'email': User.objects.get(username='selam.b').email})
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
        self.assertNotIn(NEW, str(list(AuditLog.objects.values_list('context_summary', flat=True))))

    def test_request_answers_the_same_for_unknown_and_inactive_accounts(self):
        c = self.fresh()
        known = self.post(c, '/api/v1/auth/password-reset/', {'email': 'nobody@example.org'}).json()
        User.objects.filter(username='yonas.g').update(account_status='suspended')
        inactive = self.post(c, '/api/v1/auth/password-reset/', {'email': User.objects.get(username='yonas.g').email}).json()
        self.assertEqual(known, inactive)
        self.assertEqual(len(mail.outbox), 0)
        self.assertEqual(self.post(c, '/api/v1/auth/password-reset/', {'email': 'not-an-email'}).status_code, 400)

    def test_bad_links_and_rate_limit(self):
        c = self.fresh()
        for body in [{'uid': 'zz', 'token': 'x', 'password': NEW}, {'uid': '', 'token': '', 'password': ''}, {'uid': 'MQ', 'token': 'bad-token', 'password': NEW}]:
            self.assertEqual(self.post(c, '/api/v1/auth/password-reset/confirm/', body).status_code, 400)
        email = User.objects.get(username='selam.b').email
        codes = [self.post(c, '/api/v1/auth/password-reset/', {'email': email}).status_code for _ in range(7)]
        self.assertEqual(codes[:5], [200] * 5)
        self.assertEqual(codes[5:], [429, 429])
        self.assertEqual(len(mail.outbox), 5)

    def test_reset_needs_csrf_token(self):
        res = Client(enforce_csrf_checks=True).post('/api/v1/auth/password-reset/', {'email': 'a@b.co'}, content_type='application/json')
        self.assertEqual(res.status_code, 403)

    def test_expired_token_is_refused(self):
        c = self.fresh()
        self.post(c, '/api/v1/auth/password-reset/', {'email': User.objects.get(username='selam.b').email})
        uid, token = re.search(r'uid=([^&\s]+)&token=([^\s]+)', mail.outbox[0].body).groups()
        with self.settings(PASSWORD_RESET_TIMEOUT=-1):
            self.assertEqual(self.post(c, '/api/v1/auth/password-reset/confirm/', {'uid': uid, 'token': token, 'password': NEW}).status_code, 400)

    def test_admin_can_send_a_reset_link_but_nobody_else(self):
        admin, _ = self.login('dawit.a')
        target = User.objects.get(username='mulu.t')
        url = f'/api/v1/admin/accounts/{target.pk}/send-reset/'
        self.assertEqual(self.post(admin, url, {}).status_code, 200)
        self.assertEqual(mail.outbox[0].to, [target.email])
        self.assertTrue(AuditLog.objects.filter(action='password_reset_sent_by_admin').exists())
        for u in ['selam.b', 'mulu.t', 'hana.g', 'abel.k', 'rahel.m']:
            c, _ = self.login(u)
            self.assertEqual(self.post(c, url, {}).status_code, 403, u)
        User.objects.filter(pk=target.pk).update(account_status='suspended')
        self.assertEqual(self.post(admin, url, {}).status_code, 400)

    def test_successful_reset_clears_a_login_lockout(self):
        for _ in range(5):
            self.login('selam.b', 'wrong-password-1')
        self.assertEqual(self.login('selam.b')[1].status_code, 429)
        c = self.fresh()
        self.post(c, '/api/v1/auth/password-reset/', {'email': User.objects.get(username='selam.b').email})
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
        user = User.objects.get(username='selam.b')
        user.set_password(NEW)
        user.save()
        self.assertEqual(c.get('/api/v1/auth/me/').status_code, 401)


class FirstAdminTests(TestCase):
    def run_cmd(self, **kw):
        import os
        from io import StringIO
        os.environ['TEST_ADMIN_PW'] = kw.pop('pw', NEW)
        self.addCleanup(os.environ.pop, 'TEST_ADMIN_PW', None)
        out = StringIO()
        call_command('create_first_admin', '--username', 'root.admin', '--email', 'root@example.test', '--full-name', 'Root Admin',
                     '--password-env', 'TEST_ADMIN_PW', stdout=out, **kw)
        return out.getvalue()

    def test_creates_one_admin_who_can_log_in_then_refuses(self):
        from django.core.management.base import CommandError
        self.assertIn('created', self.run_cmd())
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        res = c.post('/api/v1/auth/login/', {'username': 'root.admin', 'password': NEW}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        self.assertEqual((res.status_code, res.json()['role']), (200, 'admin'))
        with self.assertRaises(CommandError):
            self.run_cmd()

    def test_rejects_a_weak_password(self):
        from django.core.management.base import CommandError
        with self.assertRaises(CommandError):
            self.run_cmd(pw='12345678')
        self.assertFalse(User.objects.filter(username='root.admin').exists())

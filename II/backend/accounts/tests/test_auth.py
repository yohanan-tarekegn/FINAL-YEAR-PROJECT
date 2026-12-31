from django.core.cache import cache
from django.test import Client, TestCase

from accounts.models import AuditLog, Role
from .helpers import PASSWORD, make_user

CSRF, LOGIN, LOGOUT, ME = (f'/api/v1/auth/{p}/' for p in ('csrf', 'login', 'logout', 'me'))


class AuthTests(TestCase):
    def setUp(self):
        cache.clear()
        self.user = make_user('selam')
        self.client = Client(enforce_csrf_checks=True)

    def csrf(self):
        self.client.get(CSRF)
        return self.client.cookies['csrftoken'].value

    def post(self, url, data=None, token=None):
        token = token or self.csrf()
        return self.client.post(url, data or {}, content_type='application/json', HTTP_X_CSRFTOKEN=token)

    def login(self, username='selam', password=PASSWORD):
        return self.post(LOGIN, {'email': username + '@example.test', 'password': password})

    def test_csrf_endpoint_sets_cookie(self):
        self.assertEqual(self.client.get(CSRF).status_code, 200)
        self.assertIn('csrftoken', self.client.cookies)

    def test_login_success_returns_user_and_session(self):
        res = self.login()
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json(), {'user_id': str(self.user.user_id), 'full_name': 'Test selam',
                                      'email': 'selam' + '@example.test', 'role': 'student', 'roles': ['student'], 'unread_notifications': 0})
        self.assertTrue(self.client.cookies['sessionid']['httponly'])
        self.assertEqual(self.client.get(ME).json()['email'], 'selam@example.test')

    def test_password_is_hashed(self):
        self.assertNotEqual(self.user.password, PASSWORD)
        self.assertTrue(self.user.password.startswith(('md5$', 'pbkdf2_')))

    def test_login_requires_csrf_token(self):
        res = self.client.post(LOGIN, {'email': 'selam' + '@example.test', 'password': PASSWORD}, content_type='application/json')
        self.assertEqual(res.status_code, 403)
        self.assertEqual(self.client.get(ME).status_code, 401)

    def test_wrong_password_and_unknown_user_give_same_401(self):
        a, b = self.login(password='wrong'), self.login(username='nobody')
        self.assertEqual((a.status_code, b.status_code), (401, 401))
        self.assertEqual(a.json(), b.json())

    def test_missing_fields_400(self):
        self.assertEqual(self.post(LOGIN, {'email': 'selam' + '@example.test'}).status_code, 400)

    def test_non_active_accounts_are_refused_with_403(self):
        for status, word in (('suspended', 'suspended'), ('unverified', 'verified')):
            make_user(f'u_{status}', status=status)
            res = self.login(f'u_{status}')
            self.assertEqual(res.status_code, 403, status)
            self.assertIn(word, res.json()['detail'].lower())
            self.assertEqual(self.client.get(ME).status_code, 401)

    def test_suspended_status_not_revealed_for_wrong_password(self):
        make_user('sus', status='suspended')
        self.assertEqual(self.login('sus', 'wrong').status_code, 401)

    def test_account_without_role_cannot_log_in(self):
        make_user('norole', role=None)
        self.assertEqual(self.login('norole').status_code, 403)

    def test_me_requires_login(self):
        self.assertEqual(self.client.get(ME).status_code, 401)

    def test_logout_ends_session_and_requires_csrf(self):
        self.login()
        self.assertEqual(self.client.post(LOGOUT, content_type='application/json').status_code, 403)
        self.assertEqual(self.client.get(ME).status_code, 200)  # still logged in
        self.assertEqual(self.post(LOGOUT, token=self.client.cookies['csrftoken'].value).status_code, 204)
        self.assertEqual(self.client.get(ME).status_code, 401)

    def test_logout_when_anonymous_is_401(self):
        self.assertEqual(self.post(LOGOUT).status_code, 401)

    def test_session_stops_working_when_account_suspended(self):
        self.login()
        self.user.account_status = 'suspended'
        self.user.save()
        self.assertEqual(self.client.get(ME).status_code, 401)

    def test_login_is_rate_limited_per_email(self):
        for _ in range(5):
            self.assertEqual(self.login(password='wrong').status_code, 401)
        self.assertEqual(self.login().status_code, 429)  # even the right password is refused
        self.assertEqual(self.login(username='someone-else').status_code, 401)

    def test_successful_login_resets_failure_count(self):
        for _ in range(4):
            self.login(password='wrong')
        self.assertEqual(self.login().status_code, 200)
        for _ in range(4):
            self.assertEqual(self.login(password='wrong').status_code, 401)

    def test_audit_log_records_events_without_secrets(self):
        self.login(password='wrong')
        self.login()
        self.post(LOGOUT, token=self.client.cookies['csrftoken'].value)
        self.assertEqual(list(AuditLog.objects.order_by('created_at').values_list('action', flat=True)),
                         ['login_failed', 'login_success', 'logout'])
        self.assertNotIn('wrong', str(list(AuditLog.objects.values())))

    def test_audit_log_is_append_only(self):
        entry = AuditLog.record('x')
        with self.assertRaises(PermissionError):
            entry.save()
        with self.assertRaises(PermissionError):
            entry.delete()

    def test_four_roles_exist(self):
        self.assertEqual(set(Role.objects.values_list('role_name', flat=True)), {'student', 'registrar', 'lecturer', 'head'})

    def test_login_is_by_email_and_ignores_letter_case(self):
        self.assertEqual(self.post(LOGIN, {'email': 'SELAM@Example.test', 'password': PASSWORD}).status_code, 200)

    def test_username_login_is_gone(self):
        self.assertEqual(self.post(LOGIN, {'username': 'selam', 'password': PASSWORD}).status_code, 400)

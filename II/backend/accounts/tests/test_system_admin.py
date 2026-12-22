from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from accounts.models import AuditLog, SystemConfiguration
from accounts.tests.helpers import PASSWORD

BASE = '/api/v1/admin/'


@override_settings(DEBUG=True)
class SystemAdminTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)

    def login(self, username):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': username, 'password': PASSWORD}, content_type='application/json',
               HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def send(self, c, method, url, data=None):
        return getattr(c, method)(url, data, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def setUp(self):
        self.admin = self.login('dawit.a')

    def test_only_admin_can_use_these_endpoints(self):
        urls = [('get', 'roles/'), ('get', 'configuration/'), ('patch', 'configuration/minimum_pass_grade_points/'), ('get', 'audit/')]
        for username in ['selam.b', 'mulu.t', 'hana.g', 'abel.k', 'rahel.m']:
            c = self.login(username)
            for method, path in urls:
                self.assertEqual(self.send(c, method, BASE + path, {}).status_code, 403, (username, path))
        anon = Client()
        for _, path in urls:
            self.assertEqual(anon.get(BASE + path).status_code, 401)

    # --- roles ---
    def test_roles_overview(self):
        roles = {r['role_name']: r for r in self.admin.get(BASE + 'roles/').json()['roles']}
        self.assertEqual(list(roles), ['student', 'lecturer', 'advisor', 'head', 'admin', 'placement'])
        self.assertEqual((roles['student']['accounts'], roles['admin']['active_accounts']), (2, 1))
        self.assertIn('academic decisions', roles['admin']['permitted_operations'])
        self.assertEqual(self.send(self.admin, 'post', BASE + 'roles/', {}).status_code, 405)

    # --- configuration ---
    def setting(self, key):
        return [s for s in self.admin.get(BASE + 'configuration/').json()['settings'] if s['key'] == key][0]

    def patch(self, key, value):
        return self.send(self.admin, 'patch', f'{BASE}configuration/{key}/', {'value': value})

    def test_configuration_list_and_pass_mark_flow(self):
        self.assertEqual(self.setting('minimum_pass_grade_points')['value'], '1.00')  # dev seed sample
        res = self.patch('minimum_pass_grade_points', '2')
        self.assertEqual((res.status_code, res.json()['value'], res.json()['updated_by']), (200, '2.00', 'dawit.a'))
        entry = AuditLog.objects.get(action='configuration_changed')
        self.assertEqual(entry.context_summary, {'key': 'minimum_pass_grade_points', 'from': '1.00', 'to': '2.00'})
        self.patch('minimum_pass_grade_points', '2.00')  # no change: no new audit row
        self.assertEqual(AuditLog.objects.filter(action='configuration_changed').count(), 1)
        self.assertEqual(self.patch('minimum_pass_grade_points', None).json()['value'], None)  # cleared
        self.assertFalse(SystemConfiguration.objects.filter(configuration_key='minimum_pass_grade_points').exists())

    def test_pass_mark_changes_student_progress(self):
        student = self.login('selam.b')
        self.patch('minimum_pass_grade_points', '3.5')  # every sample grade B (3.00) now fails
        statuses = {c['course_code']: c['status'] for c in student.get('/api/v1/students/me/progress/').json()['courses']}
        self.assertEqual(statuses['SAMPLE-H11'], 'failed')
        self.patch('minimum_pass_grade_points', None)
        progress = student.get('/api/v1/students/me/progress/').json()
        self.assertFalse(progress['pass_rule_configured'])
        self.assertEqual({c['course_code']: c['status'] for c in progress['courses']}['SAMPLE-H11'], 'result_recorded')

    def test_configuration_validation(self):
        for value in ['abc', '-1', '10', 'NaN', '']:
            self.assertEqual(self.patch('minimum_pass_grade_points', value).status_code, 400, value)
        self.assertEqual(self.patch('advanced_feature_departments', 'ZZ').status_code, 400)
        self.assertEqual(self.send(self.admin, 'patch', BASE + 'configuration/nope/', {'value': '1'}).status_code, 404)
        self.assertEqual(self.send(self.admin, 'patch', BASE + 'configuration/minimum_pass_grade_points/', {}).status_code, 400)

    def test_advanced_departments_setting_controls_student_features(self):
        student = self.login('selam.b')
        self.assertTrue(student.get('/api/v1/students/me/dashboard/').json()['features']['prediction'])
        self.assertEqual(self.patch('advanced_feature_departments', 'it, IT').json()['value'], 'IT')
        dash = student.get('/api/v1/students/me/dashboard/').json()
        self.assertEqual(dash['features'], {'prediction': False, 'study_plan': False})
        self.assertTrue(self.login('yonas.g').get('/api/v1/students/me/dashboard/').json()['features']['prediction'])
        self.assertEqual(self.patch('advanced_feature_departments', '').json()['value'], '')  # none
        self.assertFalse(self.login('yonas.g').get('/api/v1/students/me/dashboard/').json()['features']['prediction'])

    # --- audit ---
    def test_audit_list_filters_and_pagination(self):
        self.patch('minimum_pass_grade_points', '2')
        data = self.admin.get(BASE + 'audit/').json()
        self.assertGreaterEqual(data['count'], 8)  # seeded accounts, login, setting change
        self.assertEqual(data['results'][0]['action'], 'configuration_changed')
        self.assertEqual(data['results'][0]['record'], 'minimum_pass_grade_points')
        one = self.admin.get(BASE + 'audit/?action=login_success').json()
        self.assertTrue(one['count'] >= 1 and all(r['action'] == 'login_success' for r in one['results']))
        self.assertEqual(one['results'][0]['record'], one['results'][0]['actor'])
        self.assertEqual(len(self.admin.get(BASE + 'audit/?page_size=3').json()['results']), 3)
        self.assertEqual(self.admin.get(BASE + 'audit/?actor=nobody').json()['count'], 0)
        self.assertEqual(self.admin.get(BASE + 'audit/?date_from=2999-01-01').json()['count'], 0)
        self.assertEqual(self.admin.get(BASE + 'audit/?date_from=bad').status_code, 400)
        self.assertEqual(self.admin.get(BASE + 'audit/?page=x').status_code, 400)
        self.assertTrue({'action': 'login_success', 'label': 'Logged in'} in one['actions'])

    def test_audit_log_has_no_write_routes(self):
        entry = AuditLog.objects.first()
        for method in ['post', 'patch', 'delete', 'put']:
            self.assertEqual(self.send(self.admin, method, BASE + 'audit/', {}).status_code, 405, method)
            self.assertIn(self.send(self.admin, method, f'{BASE}audit/{entry.pk}/', {}).status_code, (404, 405))
        self.assertTrue(AuditLog.objects.filter(pk=entry.pk).exists())

    def test_audit_never_contains_secrets(self):
        text = str([r['context_summary'] for r in self.admin.get(BASE + 'audit/?page_size=100').json()['results']])
        self.assertNotIn(PASSWORD, text)
        self.assertNotIn('password', text.lower())

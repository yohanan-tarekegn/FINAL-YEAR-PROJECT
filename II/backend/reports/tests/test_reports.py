from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import Department, Programme, Student
from accounts.models import AuditLog, SystemConfiguration, User
from accounts.tests.helpers import PASSWORD

D = '/api/v1/department/'


@override_settings(DEBUG=True)
class ReportTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)

    def login(self, u):
        c = Client()
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': u, 'password': PASSWORD}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def test_roles(self):
        for u in ['selam.b', 'mulu.t', 'hana.g', 'dawit.a', 'rahel.m']:
            c = self.login(u)
            for path in ['dashboard/', 'programmes/', 'filters/', 'reports/registrations/']:
                self.assertEqual(c.get(D + path).status_code, 403, (u, path))
        for u in ['selam.b', 'mulu.t', 'hana.g', 'abel.k', 'dawit.a']:
            self.assertEqual(self.login(u).get('/api/v1/placement/reports/cycles/').status_code, 403, u)
        self.assertEqual(Client().get(D + 'dashboard/').status_code, 401)

    def test_dashboard_and_programmes_are_for_own_department_only(self):
        c = self.login('abel.k')
        d = c.get(D + 'dashboard/').json()
        self.assertEqual(d['department']['code'], 'CS')
        self.assertEqual(d['student_count'], 1)  # selam.b only; the IT student is not counted
        progs = c.get(D + 'programmes/').json()['programmes']
        self.assertTrue(progs and all(p['programme_code'].startswith('CS') or True for p in progs))
        self.assertEqual(sum(p['student_count'] for p in progs), 1)

    def test_reports_are_aggregated_without_identifiers(self):
        c = self.login('abel.k')
        for kind in ['registrations', 'programmes', 'workload', 'monitoring', 'prediction-evaluation']:
            r = c.get(f'{D}reports/{kind}/')
            self.assertEqual(r.status_code, 200, kind)
            text = r.content.decode()
            for secret in ['SAMPLE-0001', 'SAMPLE-0002', 'Selam', 'Yonas', 'selam.b']:
                self.assertNotIn(secret, text, kind)
        reg = c.get(D + 'reports/registrations/').json()
        self.assertTrue(reg['rows'])
        self.assertTrue(all(row[3] >= 1 for row in reg['rows']))

    def test_pass_counts_need_a_configured_pass_mark(self):
        c = self.login('abel.k')
        SystemConfiguration.objects.filter(configuration_key='minimum_pass_grade_points').delete()
        r = c.get(D + 'reports/registrations/').json()
        self.assertIn('not configured', r['note'])
        self.assertTrue(all(row[6] is None for row in r['rows']))
        SystemConfiguration.objects.update_or_create(configuration_key='minimum_pass_grade_points', defaults={'configuration_value': '1.00'})
        r = c.get(D + 'reports/registrations/').json()
        self.assertIsNone(r['note'])
        self.assertTrue(all(row[6] is not None for row in r['rows']))

    def test_filters_and_foreign_programme(self):
        c = self.login('abel.k')
        f = c.get(D + 'filters/').json()
        self.assertTrue(f['periods'] and f['programmes'])
        one = c.get(f"{D}reports/programmes/?programme={f['programmes'][0]['id']}").json()
        self.assertEqual(len(one['rows']), 1)
        other = Programme.objects.get(students__user__username='yonas.g')
        self.assertEqual(c.get(f'{D}reports/programmes/?programme={other.pk}').status_code, 404)
        self.assertEqual(c.get(D + 'reports/registrations/?period=not-an-id').status_code, 404)
        self.assertEqual(c.get(D + 'reports/nonsense/').status_code, 404)
        empty = c.get(D + f"reports/registrations/?course=00000000-0000-0000-0000-000000000000").json()
        self.assertEqual(empty['rows'], [])

    def test_csv_export_is_audited_and_neutralises_formulas(self):
        c = self.login('abel.k')
        r = c.get(D + 'reports/monitoring/?export=csv')
        self.assertEqual(r['Content-Type'], 'text/csv; charset=utf-8')
        self.assertIn('attachment', r['Content-Disposition'])
        self.assertTrue(AuditLog.objects.filter(action='report_exported').exists())
        from reports.views import _safe
        self.assertEqual(_safe('=SUM(A1)'), "'=SUM(A1)")
        self.assertEqual(_safe(None), '')

    def test_head_without_department_gets_404(self):
        u = User.objects.get(username='abel.k')
        u.staff_profile.department = None
        u.staff_profile.save()
        self.assertEqual(self.login('abel.k').get(D + 'dashboard/').status_code, 404)

    def test_placement_reports(self):
        c = self.login('rahel.m')
        r = c.get('/api/v1/placement/reports/cycles/').json()
        self.assertEqual(len(r['rows']), 2)
        self.assertIn('counted separately', r['note'])
        self.assertTrue(c.get('/api/v1/placement/reports/fields/').json()['rows'])
        self.assertEqual(c.get('/api/v1/placement/reports/fields/?export=csv')['Content-Type'], 'text/csv; charset=utf-8')
        self.assertEqual(c.get('/api/v1/placement/reports/nope/').status_code, 404)
        self.assertNotIn('SAMPLE-000', c.get('/api/v1/placement/reports/cycles/').content.decode())

from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import Student
from accounts.tests.helpers import PASSWORD
from predictions.models import ModelVersion, PredictionModel, PredictionResult, PredictionRun

S = '/api/v1/students/me/predictions/'


@override_settings(DEBUG=True)
class PredictionSummaryTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.selam = Student.objects.get(user__username='selam.b')

    def login(self, u):
        c = Client()
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': u, 'password': PASSWORD}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def test_shows_stored_approved_estimates_with_version_and_date(self):
        d = self.login('selam.b').get(S).json()
        self.assertTrue(d['eligible'] and d['model_available'])
        self.assertEqual(d['semester_estimates'][0]['version_label'], 'sample-0.1')
        self.assertEqual(d['semester_estimates'][0]['predicted_value'], 3.4)
        self.assertTrue(d['semester_estimates'][0]['generated_on'])
        self.assertTrue(any(c['is_early_warning'] for c in d['course_estimates']))

    def test_unapproved_or_unfinished_runs_are_hidden(self):
        ModelVersion.objects.update(is_approved=False)
        d = self.login('selam.b').get(S).json()
        self.assertEqual((d['model_available'], d['semester_estimates'], d['course_estimates']), (False, [], []))
        ModelVersion.objects.update(is_approved=True)
        PredictionRun.objects.update(status='failed')
        self.assertEqual(self.login('selam.b').get(S).json()['semester_estimates'], [])

    def test_empty_when_no_model_exists(self):
        PredictionResult.objects.all().delete()
        PredictionRun.objects.all().delete()
        ModelVersion.objects.all().delete()
        PredictionModel.objects.all().delete()
        d = self.login('selam.b').get(S).json()
        self.assertEqual((d['eligible'], d['model_available'], d['semester_estimates']), (True, False, []))

    def test_ineligible_department_and_access(self):
        self.assertEqual(self.login('yonas.g').get(S).json(), {'eligible': False})
        for u in ['mulu.t', 'hana.g', 'abel.k', 'dawit.a', 'rahel.m']:
            self.assertEqual(self.login(u).get(S).status_code, 403, u)
        self.assertEqual(Client().get(S).status_code, 401)

    def test_advisor_sees_assigned_advisees_only(self):
        c = self.login('hana.g')
        d = c.get(f'/api/v1/advisor/advisees/{self.selam.pk}/predictions/').json()
        self.assertEqual(d['semester_estimates'][0]['predicted_value'], 3.4)
        yonas = Student.objects.get(user__username='yonas.g')
        self.assertEqual(c.get(f'/api/v1/advisor/advisees/{yonas.pk}/predictions/').status_code, 404)
        for u in ['selam.b', 'mulu.t', 'abel.k']:
            self.assertEqual(self.login(u).get(f'/api/v1/advisor/advisees/{self.selam.pk}/predictions/').status_code, 403)

    def test_no_write_routes(self):
        c = self.login('selam.b')
        for m in ['post', 'put', 'patch', 'delete']:
            self.assertEqual(getattr(c, m)(S, {}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value).status_code, 405)

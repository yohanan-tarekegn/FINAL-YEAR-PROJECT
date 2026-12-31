from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import Student
from accounts.tests.helpers import PASSWORD
from predictions.models import ModelVersion, PredictionModel, PredictionRequest, PredictionResult

S = '/api/v1/students/me/predictions/'


@override_settings(DEBUG=True)
class PredictionSummaryTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.selam = Student.objects.get(user__email='selam.b@example.test')

    def login(self, u):
        c = Client()
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'email': u + '@example.test', 'password': PASSWORD}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def test_shows_stored_estimates_with_version_date_and_indicators(self):
        d = self.login('selam.b').get(S).json()
        self.assertTrue(d['eligible'])
        self.assertIn('not grades', d['notice'])
        self.assertEqual((d['semester']['version_label'], d['semester']['predicted_gpa'], d['semester']['is_sample']), ('sample-0.1', 3.4, True))
        self.assertTrue(d['semester']['generated_on'])
        flagged = [c['latest'] for c in d['courses'] if c['latest']]
        self.assertTrue(flagged[0]['is_early_warning'])
        self.assertEqual(flagged[0]['risk_class'], 'at_risk')
        self.assertTrue(flagged[0]['indicators'][0]['text'])  # plain words, not feature names

    def test_unapproved_or_unfinished_estimates_are_hidden(self):
        ModelVersion.objects.update(is_approved=False)
        d = self.login('selam.b').get(S).json()
        self.assertEqual((d['model_available'], d['semester'], d['history']), ({'course': False, 'semester': False}, None, []))
        ModelVersion.objects.update(is_approved=True)
        PredictionRequest.objects.update(request_status='failed')
        self.assertIsNone(self.login('selam.b').get(S).json()['semester'])

    def test_empty_when_no_model_exists(self):
        PredictionRequest.objects.all().delete()
        ModelVersion.objects.all().delete()
        PredictionModel.objects.all().delete()
        d = self.login('selam.b').get(S).json()
        self.assertEqual((d['eligible'], d['model_available'], d['semester']), (True, {'course': False, 'semester': False}, None))

    def test_ineligible_department_and_access(self):
        self.assertFalse(self.login('yonas.g').get(S)['Content-Type'] == '' or self.login('yonas.g').get(S).json()['eligible'])
        for u in ['mulu.t', 'abel.k', 'rahel.m']:
            self.assertEqual(self.login(u).get(S).status_code, 403, u)
        self.assertEqual(Client().get(S).status_code, 401)

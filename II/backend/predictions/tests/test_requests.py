from datetime import timedelta
from unittest import mock

from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from academic.models import AssessmentMark, CurriculumCourse, ExternalFactor, SemesterResult, Student, StudentCourse
from accounts.models import AuditLog, Notification
from accounts.tests.helpers import PASSWORD
from predictions import client
from predictions.models import ModelVersion, PredictionRequest, PredictionResult

S = '/api/v1/students/me/predictions/'
GOOD_COURSE = {'version_label': 'sample-0.1', 'risk_probability': 0.7, 'predicted_gpa': None,
               'indicators': [{'feature_name': 'scored_fraction', 'direction': 'raises', 'contribution': 0.31, 'is_external': False}]}
GOOD_SEMESTER = {'version_label': 'sample-0.1', 'risk_probability': None, 'predicted_gpa': 3.1, 'indicators': []}


@override_settings(DEBUG=True)
class RequestTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.selam = Student.objects.get(user__email='selam.b@example.test')

    def setUp(self):
        PredictionRequest.objects.all().delete()  # start without the seeded sample estimates
        Notification.objects.all().delete()

    def login(self, u):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'email': u + '@example.test', 'password': PASSWORD}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def ask(self, c, body, confirm=True):
        if confirm and body.get('kind') == 'course' and 'student_course' in body and 'confirmed_attempt' not in body:
            sc = StudentCourse.objects.filter(pk=body['student_course']).first()
            if sc:
                body = {**body, 'confirmed_attempt': sc.attempt_number}
        return c.post(S, body, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def course(self):
        return StudentCourse.objects.filter(student=self.selam, course_status='in_progress', marks__mark__isnull=False).distinct().first()

    @mock.patch('predictions.client.predict', return_value=GOOD_COURSE)
    def test_course_request_completes_and_stores_everything(self, predict):
        sc = self.course()
        res = self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        self.assertEqual(res.status_code, 201, res.content)
        r = res.json()['result']
        self.assertEqual((r['risk_class'], r['risk_probability'], r['is_early_warning'], r['version_label']), ('at_risk', 0.7, True, 'sample-0.1'))
        self.assertTrue(r['indicators'][0]['text'])
        req = PredictionRequest.objects.get()
        self.assertEqual(req.request_status, 'completed')
        self.assertEqual(req.model_version.version_label, 'sample-0.1')
        self.assertEqual(PredictionResult.objects.get().indicators.count(), 1)
        self.assertTrue(Notification.objects.filter(student=self.selam, notification_type='warning').exists())
        self.assertTrue(AuditLog.objects.filter(action='prediction_completed').exists())

    @mock.patch('predictions.client.predict', return_value=GOOD_COURSE)
    def test_nothing_identifying_is_sent_or_stored_in_the_snapshot(self, predict):
        self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(self.course().pk)})
        task, sent = predict.call_args.args
        text = str(sent) + str(PredictionRequest.objects.get().input_snapshot)
        for secret in ('Selam', 'Bekele', 'selam.b', 'example.test', self.selam.student_number):
            self.assertNotIn(secret, text)
        self.assertEqual(task, 'course_level')
        self.assertNotIn('external_factor_level', sent)  # the approved version was not trained with factors (FR-24)

    @mock.patch('predictions.client.predict', return_value=GOOD_COURSE)
    def test_external_factor_is_sent_only_when_the_model_uses_it(self, predict):
        ModelVersion.objects.update(feature_set='full')
        sc = self.course()
        StudentCourse.objects.filter(pk=sc.pk).update(study_hours_range='3-5', attendance_range='90-up')
        self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        self.assertIn('external_factor_level', predict.call_args.args[1])
        self.assertTrue(ExternalFactor.objects.filter(student=self.selam).exists())

    @mock.patch('predictions.client.predict', return_value=GOOD_COURSE)
    def test_the_attempt_number_must_be_confirmed_and_can_be_corrected(self, predict):
        sc = self.course()
        c = self.login('selam.b')
        res = self.ask(c, {'kind': 'course', 'student_course': str(sc.pk)}, confirm=False)
        self.assertEqual(res.status_code, 422)
        self.assertIn('Confirm the attempt number', res.json()['detail'])
        res = self.ask(c, {'kind': 'course', 'student_course': str(sc.pk), 'confirmed_attempt': 2})
        self.assertEqual(res.status_code, 422)  # a number that differs from the stored one is not a confirmation
        predict.assert_not_called()
        self.assertEqual(self.ask(c, {'kind': 'course', 'student_course': str(sc.pk)}).status_code, 201)

    @mock.patch('predictions.client.predict', return_value=GOOD_COURSE)
    def test_records_only_sends_six_inputs_and_full_sends_ten(self, predict):
        sc = self.course()
        self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        records = predict.call_args.args[1]
        self.assertEqual(set(records), {'scored_fraction', 'scored_weight', 'prior_cgpa', 'course_difficulty', 'attempt_number', 'total_credits'})
        self.assertIn(records['course_difficulty'], (1, 2, 3))
        ModelVersion.objects.update(feature_set='full')
        res = self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        self.assertEqual(res.status_code, 422)  # the full model needs the study hours and attendance the student selects
        self.assertIn('study hours', res.json()['detail'])
        StudentCourse.objects.filter(pk=sc.pk).update(study_hours_range='6-10', attendance_range='75-89')
        self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        full = predict.call_args.args[1]
        self.assertEqual(len(full), 10)
        self.assertEqual((full['study_hours'], full['attendance']), (3, 3))
        self.assertGreaterEqual(full['busiest_week'], 1)

    @mock.patch('predictions.client.predict', return_value=GOOD_COURSE)
    def test_the_final_examination_mark_is_never_an_input(self, predict):
        sc = self.course()
        self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        before = predict.call_args.args[1]
        AssessmentMark.objects.create(student_course=sc, assessment_type='final', weight=40, mark=5, due_at=timezone.now() - timedelta(days=1))
        self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        self.assertEqual(predict.call_args.args[1], before)

    def test_an_unlabelled_course_cannot_be_estimated(self):
        sc = self.course()
        CurriculumCourse.objects.filter(course=sc.course_offering.course).update(difficulty_label='')
        res = self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        self.assertEqual(res.status_code, 422)
        self.assertIn('difficulty label', res.json()['detail'])

    @mock.patch('predictions.client.predict', return_value=GOOD_SEMESTER)
    def test_semester_request_gives_a_number_and_no_warning(self, predict):
        res = self.ask(self.login('selam.b'), {'kind': 'semester'})
        self.assertEqual(res.status_code, 201, res.content)
        r = res.json()['result']
        self.assertEqual((r['predicted_gpa'], r['risk_class'], r['is_early_warning']), (3.1, None, False))
        self.assertFalse(Notification.objects.filter(notification_type='warning').exists())

    @mock.patch('predictions.client.predict', side_effect=client.ServiceUnavailable('unreachable'))
    def test_stopped_service_fails_the_request_with_a_clear_message_and_no_number(self, predict):
        res = self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(self.course().pk)})
        self.assertEqual(res.status_code, 503)
        self.assertIn('not available', res.json()['detail'])
        self.assertNotIn('result', res.json())
        self.assertEqual(PredictionRequest.objects.get().request_status, 'failed')
        self.assertFalse(PredictionResult.objects.exists())
        self.assertEqual(self.login('selam.b').get('/api/v1/students/me/dashboard/').status_code, 200)  # the rest of the app works

    def test_no_approved_model_is_rejected_with_a_message_and_no_service_call(self):
        ModelVersion.objects.update(is_approved=False)
        with mock.patch('predictions.client.predict') as predict:
            res = self.ask(self.login('selam.b'), {'kind': 'semester'})
        self.assertEqual(res.status_code, 422)
        self.assertIn('no approved prediction model', res.json()['detail'])
        predict.assert_not_called()
        self.assertEqual(PredictionRequest.objects.get().request_status, 'rejected')

    @mock.patch('predictions.client.predict', return_value=GOOD_COURSE)
    def test_missing_data_is_rejected_before_the_model_is_called(self, predict):
        sc = self.course()
        AssessmentMark.objects.filter(student_course=sc).update(mark=None)
        res = self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        self.assertEqual(res.status_code, 422)
        self.assertIn('not entered any marks', res.json()['detail'])
        predict.assert_not_called()
        SemesterResult.objects.all().delete()
        self.assertIn('earlier semester', self.ask(self.login('selam.b'), {'kind': 'semester'}).json()['detail'])

    @mock.patch('predictions.client.predict', return_value=GOOD_COURSE)
    def test_marks_not_yet_due_are_left_out(self, predict):
        sc = self.course()
        AssessmentMark.objects.filter(student_course=sc).update(due_at=timezone.now() + timedelta(days=5))
        res = self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
        self.assertEqual(res.status_code, 422)  # nothing recorded after the prediction point is used

    @mock.patch('predictions.client.predict')
    def test_bad_service_answers_are_not_stored(self, predict):
        sc = self.course()
        bad = [{**GOOD_COURSE, 'version_label': 'other-9'}, {**GOOD_COURSE, 'risk_probability': 7},
               {**GOOD_COURSE, 'indicators': [{'feature_name': 'student_name', 'direction': 'raises', 'contribution': 1, 'is_external': False}]},
               {**GOOD_COURSE, 'indicators': [{'feature_name': 'external_factor_level', 'direction': 'raises', 'contribution': 1, 'is_external': True}]},
               {**GOOD_COURSE, 'risk_probability': None}, {}]
        for body in bad:
            predict.return_value = body
            res = self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(sc.pk)})
            self.assertEqual(res.status_code, 503, body)
        self.assertFalse(PredictionResult.objects.exists())

    @mock.patch('predictions.client.predict', return_value=GOOD_COURSE)
    def test_no_threshold_means_no_class_and_no_warning(self, predict):
        ModelVersion.objects.update(risk_threshold=None)
        res = self.ask(self.login('selam.b'), {'kind': 'course', 'student_course': str(self.course().pk)}).json()
        self.assertEqual((res['result']['risk_class'], res['result']['is_early_warning']), (None, False))
        self.assertIn('No risk threshold', res['detail'])

    def test_it_student_cannot_get_a_prediction_even_through_the_api(self):
        yonas = Student.objects.get(user__email='yonas.g@example.test')
        sc = StudentCourse.objects.filter(student=yonas).first()
        with mock.patch('predictions.client.predict') as predict:
            c = self.login('yonas.g')
            for body in ({'kind': 'semester'}, {'kind': 'course', 'student_course': str(sc.pk)}):
                res = self.ask(c, body)
                self.assertEqual(res.status_code, 403)
                self.assertIn('Computer Science', res.json()['detail'])
        predict.assert_not_called()
        self.assertFalse(PredictionRequest.objects.filter(student=yonas).exists())

    def test_validation_ownership_and_roles(self):
        c = self.login('selam.b')
        self.assertEqual(self.ask(c, {'kind': 'x'}).status_code, 400)
        self.assertEqual(self.ask(c, {'kind': 'course'}).status_code, 400)
        other = StudentCourse.objects.exclude(student=self.selam).first()
        self.assertEqual(self.ask(c, {'kind': 'course', 'student_course': str(other.pk)}).status_code, 400)
        for u in ('mulu.t', 'abel.k', 'rahel.m'):
            self.assertEqual(self.ask(self.login(u), {'kind': 'semester'}).status_code, 403)
        self.assertEqual(Client().post(S, {}, content_type='application/json').status_code, 401)

    def test_client_reports_unconfigured_and_unreachable_service(self):
        with override_settings(PREDICTION_SERVICE_URL='', PREDICTION_SERVICE_KEY=''):
            with self.assertRaises(client.ServiceUnavailable):
                client.predict('course_level', {})
        with override_settings(PREDICTION_SERVICE_URL='http://127.0.0.1:9', PREDICTION_SERVICE_KEY='k', PREDICTION_SERVICE_TIMEOUT=1):
            with self.assertRaises(client.ServiceUnavailable):
                client.predict('course_level', {})

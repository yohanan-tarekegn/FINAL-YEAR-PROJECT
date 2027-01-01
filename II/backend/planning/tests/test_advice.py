
from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import AssessmentMark, ExternalFactor, ExternalFactorCategory, Student, StudentCourse
from accounts.models import AuditLog
from accounts.tests.helpers import PASSWORD
from planning import advice
from planning.models import AdviceRecord

A = '/api/v1/students/me/advice/'


@override_settings(DEBUG=True)
class AdviceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.selam = Student.objects.get(user__email='selam.b@example.test')

    def login(self, name):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'email': name + '@example.test', 'password': PASSWORD}, content_type='application/json',
               HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def ask(self, c, body):
        return c.post(A, body, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def course(self):
        return StudentCourse.objects.filter(student=self.selam, course_offering__academic_period__status='published').first()

    def test_overview_lists_topics_courses_and_history(self):
        d = self.login('selam.b').get(A).json()
        self.assertEqual([t['value'] for t in d['topics']], ['course_risk', 'course_choice', 'repeated_course', 'workload'])
        self.assertEqual(len(d['courses']), 5)
        self.assertEqual(d['history'], [])

    def test_course_risk_without_a_prediction_sends_the_student_to_the_lecturer_and_names_no_risk_level(self):
        c = self.login('selam.b')
        sc = self.course()
        sc.prediction_requests.all().delete()
        res = self.ask(c, {'topic': 'course_risk', 'student_course': str(sc.pk)})
        self.assertEqual(res.status_code, 201, res.content)
        d = res.json()
        self.assertIn('No prediction exists', d['advice_text'])
        self.assertIn('speak with the lecturer', d['advice_text'])
        self.assertIn('Your own entered marks', d['rule_basis'])
        self.assertEqual(AdviceRecord.objects.filter(student=self.selam).count(), 1)  # stored in the history (FR-39)
        self.assertEqual(c.get(A).json()['history'][0]['id'], d['id'])
        self.assertTrue(AuditLog.objects.filter(action='advice_created').exists())

    def test_course_risk_uses_the_stored_prediction_and_calls_it_an_estimate(self):
        sc = StudentCourse.objects.filter(student=self.selam, prediction_requests__isnull=False).first()
        d = self.ask(self.login('selam.b'), {'topic': 'course_risk', 'student_course': str(sc.pk)}).json()
        self.assertIn('not a result', d['advice_text'])
        self.assertIn('estimate and not a grade', d['rule_basis'])
        self.assertIsNotNone(AdviceRecord.objects.get(pk=d['id']).prediction_result_id)

    def test_low_attendance_on_an_at_risk_course_and_the_rule_version_are_kept(self):
        sc = StudentCourse.objects.filter(student=self.selam, prediction_requests__isnull=False).first()
        d = self.ask(self.login('selam.b'), {'topic': 'course_risk', 'student_course': str(sc.pk)}).json()
        self.assertNotIn('attendance', d['advice_text'])
        self.assertEqual(d['rule_version'], 'advice-rules-1')  # FR-35
        StudentCourse.objects.filter(pk=sc.pk).update(attendance_range='below-50')
        d = self.ask(self.login('selam.b'), {'topic': 'course_risk', 'student_course': str(sc.pk)}).json()
        self.assertIn('Attend the remaining classes', d['advice_text'])
        self.assertEqual(AdviceRecord.objects.get(pk=d['id']).rule_version, 'advice-rules-1')

    def test_external_factor_is_considered_and_flagged_with_the_marker(self):
        ExternalFactor.objects.filter(student=self.selam).delete()
        period = self.course().course_offering.academic_period
        ExternalFactorCategory.objects.create(external_factor=ExternalFactor.objects.create(student=self.selam, academic_period=period, impact_level=3), category='illness')
        d = self.ask(self.login('selam.b'), {'topic': 'course_risk', 'student_course': str(self.course().pk)}).json()
        self.assertTrue(d['uses_external_factor'])
        before, after = d['advice_text'].split(advice.FACTOR_MARKER)
        self.assertNotIn('illness', before)
        self.assertIn('trust', after)  # high level: also a trusted or responsible person
        plain = self.ask(self.login('selam.b'), {'topic': 'repeated_course'}).json()
        self.assertFalse(plain['uses_external_factor'])  # factors are not used for topics they do not bear on

    def test_other_topics_give_reasons(self):
        c = self.login('selam.b')
        for topic in ('course_choice', 'repeated_course', 'workload'):
            res = self.ask(c, {'topic': topic})
            self.assertEqual(res.status_code, 201, (topic, res.content))
            self.assertTrue(res.json()['rule_basis'])
        self.assertIn('prerequisites', self.ask(c, {'topic': 'course_choice'}).json()['advice_text'])

    def test_it_student_can_ask_for_workload_advice(self):
        self.assertEqual(self.ask(self.login('yonas.g'), {'topic': 'workload'}).status_code, 201)

    def test_validation_and_ownership(self):
        c = self.login('selam.b')
        self.assertEqual(self.ask(c, {'topic': 'luck'}).status_code, 400)
        self.assertEqual(self.ask(c, {'topic': 'course_risk'}).status_code, 422)  # a course is needed
        yonas_course = StudentCourse.objects.filter(student__user__email='yonas.g@example.test').first()
        self.assertEqual(self.ask(c, {'topic': 'course_risk', 'student_course': str(yonas_course.pk)}).status_code, 400)
        self.assertEqual(self.ask(c, {'topic': 'course_risk', 'student_course': 'nope'}).status_code, 400)

    def test_history_is_private_and_staff_are_refused(self):
        self.ask(self.login('selam.b'), {'topic': 'workload'})
        self.assertEqual(self.login('yonas.g').get(A).json()['history'], [])
        for name in ('mulu.t', 'abel.k', 'rahel.m'):
            c = self.login(name)
            self.assertEqual(c.get(A).status_code, 403)
            self.assertEqual(self.ask(c, {'topic': 'workload'}).status_code, 403)
        self.assertEqual(Client().get(A).status_code, 401)

    def test_missing_prerequisite_is_reported(self):
        from academic.models import Prerequisite
        sc = self.course()
        other = StudentCourse.objects.filter(student=self.selam, course_status='in_progress').exclude(pk=sc.pk).first().course_offering.course
        Prerequisite.objects.get_or_create(course=sc.course_offering.course, prerequisite_course=other)
        AssessmentMark.objects.filter(student_course=sc).delete()
        text = self.ask(self.login('selam.b'), {'topic': 'course_risk', 'student_course': str(sc.pk)}).json()['advice_text']
        self.assertIn('Prerequisites you have not completed', text)

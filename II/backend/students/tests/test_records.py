from django.core.management import call_command
from django.db import connection
from django.test import Client, TestCase, override_settings
from django.test.utils import CaptureQueriesContext

from academic.models import (Course, CourseOffering, CourseResult, Prerequisite, Registration, Student)
from accounts.models import SystemConfiguration
from accounts.tests.helpers import PASSWORD, make_user
from predictions.models import PredictionResult

PAGES = ['profile', 'records', 'courses', 'progress']


def url(page):
    return f'/api/v1/students/me/{page}/'


@override_settings(DEBUG=True)
class RecordsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)

    def login(self, username):
        client = Client(enforce_csrf_checks=True)
        client.get('/api/v1/auth/csrf/')
        client.post('/api/v1/auth/login/', {'email': username + '@example.test', 'password': PASSWORD}, content_type='application/json',
                    HTTP_X_CSRFTOKEN=client.cookies['csrftoken'].value)
        return client

    def get(self, page, username='selam.b'):
        res = self.login(username).get(url(page))
        self.assertEqual(res.status_code, 200, res.content)
        return res.json()

    def set_rule(self, value):
        SystemConfiguration.objects.filter(configuration_key=SystemConfiguration.PASS_GRADE_POINTS).delete()
        if value is not None:
            SystemConfiguration.objects.create(configuration_key=SystemConfiguration.PASS_GRADE_POINTS, configuration_value=value)

    # --- access ---
    def test_only_students_may_read_these_pages(self):
        for page in PAGES:
            for username in ['mulu.t', 'abel.k', 'rahel.m']:
                self.assertEqual(self.login(username).get(url(page)).status_code, 403, (page, username))
            self.assertEqual(Client().get(url(page)).status_code, 401)

    def test_student_without_profile_gets_404(self):
        make_user('noprofile', role='student')
        for page in PAGES:
            self.assertEqual(self.login('noprofile').get(url(page)).status_code, 404)

    def test_post_is_not_allowed(self):
        client = self.login('selam.b')
        res = client.post(url('records'), {}, content_type='application/json', HTTP_X_CSRFTOKEN=client.cookies['csrftoken'].value)
        self.assertEqual(res.status_code, 405)

    # --- profile ---
    def test_profile(self):
        p = self.get('profile')
        self.assertEqual((p['full_name'], p['department_name'], p['curriculum_version']),
                         ('Selam Bekele', 'Computer Science', 'Sample curriculum'))
        self.assertEqual(p['email'], 'selam.b@example.test')
        self.assertNotIn('password', str(p))
        self.assertEqual(self.get('profile', 'yonas.g')['department_name'], 'Information Technology')

    # --- records ---
    def test_records_group_by_period_newest_first_with_official_summary(self):
        r = self.get('records')
        self.assertEqual(r['periods'][0]['label'], '2026/27 Semester I')
        self.assertEqual(r['periods'][0]['summary'], None)  # no official summary yet for the open period
        closed = [p for p in r['periods'] if p['label'] == '2025/26 Semester II'][0]
        self.assertEqual(closed['summary']['semester_gpa'], 3.52)
        self.assertEqual(sum(c['credit_hours'] for c in closed['courses']), closed['summary']['semester_credits'])
        course = closed['courses'][0]
        self.assertEqual((course['final_result']['letter_grade'], course['final_result']['result_status']), ('B', 'final'))

    def test_repeat_attempts_are_separate_rows(self):
        rows = [c for p in self.get('records')['periods'] for c in p['courses'] if c['course_code'] == 'SAMPLE-HR']
        self.assertEqual(sorted((c['attempt_number'], c['final_result']['letter_grade']) for c in rows), [(1, 'F'), (2, 'B')])

    def test_current_marks_have_no_final_result(self):
        current = self.get('records')['periods'][0]
        compiler = [c for c in current['courses'] if c['course_title'] == 'Compiler Design'][0]
        self.assertIsNone(compiler['final_result'])
        self.assertEqual([a['score'] for a in compiler['assessments']], [8.0, 11.0, None])

    def test_rejected_and_recorded_registrations_are_not_history(self):
        student = Student.objects.get(user__email='selam.b@example.test')
        offering = CourseOffering.objects.filter(registrations__student=student).first()
        Registration.objects.create(student=student, offering=offering, registration_status='rejected', attempt_number=9,
                                    registered_at='2026-01-01T00:00:00Z')
        attempts = [c['attempt_number'] for p in self.get('records')['periods'] for c in p['courses']]
        self.assertNotIn(9, attempts)

    def test_records_never_contain_estimates(self):
        text = str(self.get('records')) + str(self.get('courses')) + str(self.get('progress'))
        for result in PredictionResult.objects.all():
            self.assertNotIn(result.explanation_summary, text)
        self.assertNotIn('sample-0.1', text)

    def test_students_see_only_their_own_records(self):
        titles = {c['course_title'] for p in self.get('records', 'yonas.g')['periods'] for c in p['courses']}
        self.assertEqual(titles, {'Sample IT course'})

    # --- courses ---
    def test_courses_show_only_verified_prerequisites(self):
        courses = {c['course_code']: c for c in self.get('courses')['courses']}
        self.assertEqual([p['course_code'] for p in courses['SAMPLE-401']['prerequisites']], ['SAMPLE-H21'])
        self.assertEqual(courses['SAMPLE-404']['prerequisites'], [])  # exists but is unverified
        self.assertTrue(Prerequisite.objects.filter(course__course_code='SAMPLE-404', is_verified=False).exists())
        self.assertTrue(courses['SAMPLE-401']['registered_now'])
        self.assertFalse(courses['SAMPLE-O1']['registered_now'])
        self.assertEqual(len(courses), 26 - 1)  # 18 past + 2 not yet taken + 5 current

    def test_no_curriculum_is_reported_not_guessed(self):
        Student.objects.filter(user__email='selam.b@example.test').update(curriculum_version=None)
        self.assertEqual(self.get('courses'), {'curriculum': None, 'courses': []})
        progress = self.get('progress')
        self.assertIsNone(progress['required_credits'])
        self.assertEqual(progress['courses'], [])

    # --- progress ---
    def statuses(self):
        return {c['course_code']: c['status'] for c in self.get('progress')['courses']}

    def test_progress_with_pass_rule(self):
        p = self.get('progress')
        self.assertTrue(p['pass_rule_configured'])
        s = self.statuses()
        self.assertEqual((s['SAMPLE-HR'], s['SAMPLE-H11'], s['SAMPLE-401'], s['SAMPLE-O1']),
                         ('completed', 'completed', 'in_progress', 'outstanding'))
        self.assertEqual(p['totals']['completed']['credits'], 106.0)
        self.assertEqual(p['totals']['in_progress']['credits'], 17.0)
        self.assertEqual(p['totals']['outstanding']['credits'], 19.0)
        self.assertEqual(p['required_credits'], 142.0)
        self.assertEqual([c['attempts'] for c in p['courses'] if c['course_code'] == 'SAMPLE-HR'], [2])

    def test_failed_course_counts_as_failed_when_not_repeated(self):
        CourseResult.objects.filter(registration__attempt_number=2, registration__offering__course__course_code='SAMPLE-HR').update(
            grade_points='0.00', letter_grade='F')
        self.assertEqual(self.statuses()['SAMPLE-HR'], 'failed')

    def test_without_pass_rule_nothing_is_called_passed_or_failed(self):
        self.set_rule(None)
        p = self.get('progress')
        self.assertFalse(p['pass_rule_configured'])
        self.assertTrue(set(self.statuses().values()) <= {'result_recorded', 'in_progress', 'outstanding'})
        self.assertNotIn('completed', p['totals'])
        self.assertNotIn('failed', p['totals'])
        self.set_rule('not a number')
        self.assertFalse(self.get('progress')['pass_rule_configured'])

    def test_query_count_is_flat(self):
        client = self.login('selam.b')
        counts = {}
        for page in PAGES:
            with CaptureQueriesContext(connection) as q:
                client.get(url(page))
            counts[page] = len(q)
        student = Student.objects.get(user__email='selam.b@example.test')
        offering = CourseOffering.objects.filter(registrations__student=student).first()
        for i in range(10):
            course = Course.objects.create(course_code=f'Z{i}', course_title=f'Z{i}', credit_hours=3, status='active')
            Registration.objects.create(student=student, offering=CourseOffering.objects.create(
                course=course, academic_period=offering.academic_period, section='A'),
                registration_status='registered', attempt_number=1, registered_at='2026-01-01T00:00:00Z')
        for page in PAGES:
            with CaptureQueriesContext(connection) as q:
                client.get(url(page))
            self.assertEqual(len(q), counts[page], page)

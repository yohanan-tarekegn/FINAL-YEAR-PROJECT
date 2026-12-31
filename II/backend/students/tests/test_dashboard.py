from datetime import timedelta

from django.core.management import call_command
from django.db import connection
from django.test import Client, TestCase, override_settings
from django.test.utils import CaptureQueriesContext
from django.utils import timezone

from academic.models import (AcademicPeriod, Assessment, AssessmentResult, Course, CourseOffering, Registration,
                             Student)
from accounts.models import User
from accounts.tests.helpers import PASSWORD, make_user
from planning.models import StudyPlanItem
from predictions.models import ModelVersion, PredictionResult, PredictionRun

URL = '/api/v1/students/me/dashboard/'
ITEM = '/api/v1/study-plan-items/{}/'
ROLES = ['lecturer', 'head', 'registrar']


@override_settings(DEBUG=True)
class DashboardTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)

    def login(self, username):
        client = Client(enforce_csrf_checks=True)
        client.get('/api/v1/auth/csrf/')
        res = client.post('/api/v1/auth/login/', {'email': username + '@example.test', 'password': PASSWORD},
                          content_type='application/json', HTTP_X_CSRFTOKEN=client.cookies['csrftoken'].value)
        self.assertEqual(res.status_code, 200)
        return client

    def patch(self, client, item, status):
        return client.patch(ITEM.format(item), {'completion_status': status}, content_type='application/json',
                            HTTP_X_CSRFTOKEN=client.cookies['csrftoken'].value)

    def dashboard(self, username='selam.b'):
        res = self.login(username).get(URL)
        self.assertEqual(res.status_code, 200, res.content)
        return res.json()

    # --- access ---
    def test_only_students_may_open_the_dashboard(self):
        for username in ['mulu.t', 'abel.k', 'rahel.m']:
            self.assertEqual(self.login(username).get(URL).status_code, 403, username)
        self.assertEqual(Client().get(URL).status_code, 401)

    def test_student_without_profile_gets_404(self):
        make_user('noprofile', role='student')
        self.assertEqual(self.login('noprofile').get(URL).status_code, 404)

    # --- CS student ---
    def test_cs_dashboard_content(self):
        d = self.dashboard()
        self.assertEqual(d['features'], {'prediction': True, 'study_plan': True})
        self.assertEqual((d['student']['year'], d['student']['department_name']), ('Year 4', 'Computer Science'))
        self.assertEqual(d['period'], {'academic_year': '2026/27', 'semester': 'Semester I'})
        self.assertEqual(len(d['semester_summaries']), 6)
        self.assertEqual(d['cumulative_gpa'], 3.29)
        self.assertEqual(d['progress'], {'completed_credits': 106.0, 'registered_credits': 17.0, 'required_credits': 142.0})
        courses = {r['course_title']: r for r in d['registrations']}
        self.assertEqual((courses['Compiler Design']['score'], courses['Compiler Design']['assessed']), (19.0, 35.0))
        self.assertIsNone(courses['Final Project I']['score'])
        self.assertTrue(courses['Compiler Design']['is_early_warning'])
        self.assertFalse(courses['Machine Learning']['is_early_warning'])

    def test_estimate_is_separate_from_official_records(self):
        d = self.dashboard()
        self.assertEqual((d['estimate']['predicted_value'], d['estimate']['version_label']), (3.4, 'sample-0.1'))
        self.assertNotIn(3.4, [s['semester_gpa'] for s in d['semester_summaries']])
        self.assertEqual(d['cumulative_gpa'], 3.29)  # the estimate never changes an official figure
        self.assertNotIn('estimate', str(d['registrations']))

    def test_unapproved_or_unfinished_predictions_are_hidden(self):
        ModelVersion.objects.update(is_approved=False)
        d = self.dashboard()
        self.assertIsNone(d['estimate'])
        self.assertFalse(any(r['is_early_warning'] for r in d['registrations']))
        self.assertFalse([a for a in d['alerts'] if a['kind'] == 'warning'])
        ModelVersion.objects.update(is_approved=True)
        PredictionRun.objects.update(status='failed')
        self.assertIsNone(self.dashboard()['estimate'])

    def test_alerts_and_same_day_deadlines(self):
        d = self.dashboard()
        kinds = [a['kind'] for a in d['alerts']]
        self.assertEqual(kinds, ['warning', 'conflict'])
        self.assertIn('may need a review', d['alerts'][0]['title'])
        clashing = [x for x in d['deadlines'] if x['clash']]
        self.assertEqual({x['title'] for x in clashing}, {'Assignment 2', 'Group presentation'})
        self.assertNotIn('Test 1', [x['title'] for x in d['deadlines']])  # past and already graded

    def test_study_plan_items(self):
        d = self.dashboard()
        self.assertEqual(sorted(i['completion_status'] for i in d['study_plan']),
                         ['completed', 'in_progress', 'not_started', 'not_started'])

    def test_required_credits_null_without_verified_curriculum(self):
        Student.objects.filter(user__email='selam.b@example.test').update(curriculum_version=None)
        self.assertIsNone(self.dashboard()['progress']['required_credits'])

    def test_no_open_period(self):
        AcademicPeriod.objects.update(status='closed')
        d = self.dashboard()
        self.assertIsNone(d['period'])
        self.assertEqual((d['registrations'], d['deadlines'], d['alerts']), ([], [], []))

    # --- IT student: advanced services off (Table 3.2, FR-48) ---
    def test_it_student_gets_no_prediction_or_study_plan(self):
        d = self.dashboard('yonas.g')
        self.assertEqual(d['features'], {'prediction': False, 'study_plan': False})
        self.assertIsNone(d['estimate'])
        self.assertEqual(d['study_plan'], [])
        self.assertFalse(any(r['is_early_warning'] for r in d['registrations']))
        self.assertEqual(len(d['registrations']), 1)

    def test_it_student_flags_are_hidden_even_if_stored(self):
        it = Student.objects.get(user__email='yonas.g@example.test')
        run = PredictionRun.objects.first()
        run.pk, run.student = None, it
        run.save()
        self.assertIsNone(self.dashboard('yonas.g')['estimate'])

    # --- own data only ---
    def test_each_student_sees_only_their_own_records(self):
        cs, it = self.dashboard(), self.dashboard('yonas.g')
        self.assertNotEqual(cs['student']['student_number'], it['student']['student_number'])
        self.assertEqual([r['course_title'] for r in it['registrations']], ['Sample IT course'])

    def test_query_count_does_not_grow_with_data(self):
        client = self.login('selam.b')
        with CaptureQueriesContext(connection) as before:
            client.get(URL)
        student = Student.objects.get(user__email='selam.b@example.test')
        period = AcademicPeriod.objects.get(status='open')
        for i in range(8):
            course = Course.objects.create(course_code=f'X{i}', course_title=f'Extra {i}', credit_hours=3, status='active')
            offering = CourseOffering.objects.create(course=course, academic_period=period, section='A')
            reg = Registration.objects.create(student=student, offering=offering, registration_status='registered',
                                              attempt_number=1, registered_at=timezone.now())
            a = Assessment.objects.create(offering=offering, title='T', assessment_type='t', weight=10,
                                          due_date=timezone.localdate() + timedelta(days=i + 1))
            AssessmentResult.objects.create(assessment=a, registration=reg, score=5, recorded_at=timezone.now())
        with CaptureQueriesContext(connection) as after:
            client.get(URL)
        self.assertEqual(len(before), len(after))
        self.assertLess(len(after), 25)

    # --- study plan item updates ---
    def item(self, status, username='selam.b'):
        return StudyPlanItem.objects.filter(completion_status=status, study_plan__student__user__email=username + '@example.test').order_by('title').first()

    def test_transitions_follow_figure_4_4(self):
        client = self.login('selam.b')
        todo, doing, done = self.item('not_started'), self.item('in_progress'), self.item('completed')
        self.assertEqual(self.patch(client, todo.pk, 'completed').status_code, 400)  # must be started first
        self.assertEqual(self.patch(client, done.pk, 'not_started').status_code, 400)  # completed is final
        self.assertEqual(self.patch(client, done.pk, 'in_progress').status_code, 400)
        self.assertEqual(self.patch(client, todo.pk, 'in_progress').status_code, 200)
        res = self.patch(client, doing.pk, 'completed')
        self.assertEqual((res.status_code, res.json()['completion_status']), (200, 'completed'))
        doing.refresh_from_db()
        self.assertEqual(doing.completion_status, 'completed')
        self.assertEqual(self.patch(client, doing.pk, 'bogus').status_code, 400)

    def test_cannot_change_another_students_item(self):
        other = self.item('not_started')
        make_user('rival', role='student')
        rival = Student.objects.create(user=User.objects.get(email='rival@example.test'), student_number='R-1', admission_year=2023,
                                       academic_status='Active', programme=Student.objects.first().programme,
                                       visibility_accepted_at=timezone.now())
        self.assertEqual(self.patch(self.login('rival'), other.pk, 'in_progress').status_code, 404)
        other.refresh_from_db()
        self.assertEqual(other.completion_status, 'not_started')
        self.assertTrue(rival.pk)

    def test_item_update_requires_student_role_and_csrf(self):
        item = self.item('not_started')
        for username in ['mulu.t', 'abel.k', 'rahel.m']:
            self.assertEqual(self.patch(self.login(username), item.pk, 'in_progress').status_code, 403, username)
        client = self.login('selam.b')
        res = client.patch(ITEM.format(item.pk), {'completion_status': 'in_progress'}, content_type='application/json')
        self.assertEqual(res.status_code, 403)
        self.assertEqual(Client().patch(ITEM.format(item.pk), {}, content_type='application/json').status_code, 401)

    def test_study_planning_disabled_outside_advanced_departments(self):
        item = self.item('not_started')
        with self.settings(ADVANCED_FEATURE_DEPARTMENTS=[]):
            self.assertEqual(self.patch(self.login('selam.b'), item.pk, 'in_progress').status_code, 403)


class NewlyRegisteredStudentTests(TestCase):
    """A student who has just registered has no programme and no records yet. Every page must still answer."""

    PAGES = ['dashboard', 'progress', 'workload', 'predictions', 'study-plan']

    def test_pages_answer_for_a_student_without_programme_or_records(self):
        from accounts.services import create_student_account
        create_student_account('fresh@example.test', 'Fresh Student', PASSWORD, 'SAMPLE-8001', 2025, 'first_year', status='active')
        client = Client()
        client.force_login(User.objects.get(email='fresh@example.test'), backend='django.contrib.auth.backends.ModelBackend')
        for page in self.PAGES:
            self.assertEqual(client.get(f'/api/v1/students/me/{page}/').status_code, 200, page)
        self.assertEqual(client.get('/api/v1/notifications/').status_code, 200)
        features = client.get('/api/v1/students/me/dashboard/').json()['features']
        self.assertEqual(features, {'prediction': False, 'study_plan': False})

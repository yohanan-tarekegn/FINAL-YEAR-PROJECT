from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import (Assessment, AssessmentResult, AcademicPeriod, Course, CourseOffering, CourseResult, Registration,
                             Staff, Student)
from accounts.models import AuditLog
from accounts.tests.helpers import PASSWORD

B = '/api/v1/lecturer/'


@override_settings(DEBUG=True)
class LecturerTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.offering = CourseOffering.objects.get(course__course_code='SAMPLE-401')
        cls.other = Staff.objects.get(user__username='hana.g')  # another staff member, not a lecturer

    def login(self, username='mulu.t'):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': username, 'password': PASSWORD}, content_type='application/json',
               HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def call(self, method, path, data=None, c=None):
        c = c or self.lec
        return getattr(c, method)(B + path, data, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def setUp(self):
        self.lec = self.login()

    def own_offering_id(self):
        return str(self.offering.pk)

    # --- access ---
    def test_only_lecturers(self):
        a = Assessment.objects.filter(offering=self.offering).first()
        paths = [('get', 'dashboard/'), ('get', 'courses/'), ('get', f'courses/{self.offering.pk}/'), ('post', f'courses/{self.offering.pk}/assessments/'),
                 ('patch', f'assessments/{a.pk}/'), ('put', f'assessments/{a.pk}/scores/'), ('get', 'results/')]
        for u in ['selam.b', 'hana.g', 'abel.k', 'dawit.a', 'rahel.m']:
            c = self.login(u)
            for m, p in paths:
                self.assertEqual(self.call(m, p, {}, c).status_code, 403, (u, p))
        for m, p in paths:
            self.assertEqual(getattr(Client(), m)(B + p).status_code, 401)

    def test_csrf_needed_for_writes(self):
        res = self.lec.post(B + f'courses/{self.offering.pk}/assessments/', {'title': 'x'}, content_type='application/json')
        self.assertEqual(res.status_code, 403)

    def test_cannot_reach_another_lecturers_course(self):
        self.offering.instructor_staff = None
        self.offering.save()
        a = Assessment.objects.filter(offering=self.offering).first()
        for m, p in [('get', f'courses/{self.offering.pk}/'), ('post', f'courses/{self.offering.pk}/assessments/'),
                     ('get', f'assessments/{a.pk}/scores/'), ('put', f'assessments/{a.pk}/scores/'), ('delete', f'assessments/{a.pk}/'),
                     ('patch', f'assessments/{a.pk}/')]:
            self.assertEqual(self.call(m, p, {'title': 'x'}).status_code, 404, p)
        self.assertEqual(self.call('get', 'courses/').json(), [c for c in self.call('get', 'courses/').json() if c['offering_id'] != str(self.offering.pk)])

    # --- reading ---
    def test_dashboard_and_courses(self):
        d = self.call('get', 'dashboard/').json()
        self.assertEqual((d['period'], len(d['courses']), d['total_students']), ('2026/27 Semester I', 6, 6))
        self.assertGreaterEqual(d['scores_missing'], 1)
        rows = self.call('get', 'courses/').json()
        self.assertEqual(len(rows), 6)
        self.assertTrue(all(r['students'] == 1 for r in rows))

    def test_class_list_has_limited_fields(self):
        d = self.call('get', f'courses/{self.offering.pk}/').json()
        self.assertEqual(len(d['students']), 1)
        self.assertEqual(set(d['students'][0]), {'registration_id', 'student_number', 'full_name', 'programme', 'attempt_number', 'registration_status'})
        self.assertTrue(d['can_edit'])
        self.assertGreater(d['total_weight'], 0)

    # --- assessments ---
    def test_assessment_crud_and_validation(self):
        url = f'courses/{self.offering.pk}/assessments/'
        res = self.call('post', url, {'title': 'Quiz 9', 'assessment_type': 'quiz', 'weight': '5', 'due_date': '2027-01-10'})
        self.assertEqual(res.status_code, 201, res.content)
        aid = res.json()['assessment_id']
        for bad in [{'title': 'quiz 9'}, {'title': ''}, {'weight': '0'}, {'weight': '-1'}, {'weight': 'x'}, {'weight': '1.234'}, {'due_date': 'tomorrow'}]:
            data = {'title': 'Quiz 10', 'assessment_type': 'quiz', 'weight': '5', **bad}
            self.assertEqual(self.call('post', url, data).status_code, 400, bad)
        self.assertEqual(self.call('patch', f'assessments/{aid}/', {'weight': '8'}).json()['weight'], 8)
        self.assertEqual(self.call('delete', f'assessments/{aid}/').status_code, 204)
        actions = list(AuditLog.objects.filter(resource_id=aid).order_by('occurred_at').values_list('action', flat=True))
        self.assertEqual(actions, ['assessment_created', 'assessment_updated', 'assessment_deleted'])

    # --- scores ---
    def new_assessment(self, weight='20'):
        res = self.call('post', f'courses/{self.offering.pk}/assessments/', {'title': 'Lab', 'assessment_type': 'lab', 'weight': weight})
        return res.json()['assessment_id']

    def reg_id(self):
        return str(Registration.objects.get(offering=self.offering).pk)

    def test_scores_record_update_and_validate(self):
        aid, rid = self.new_assessment(), self.reg_id()
        put = lambda score: self.call('put', f'assessments/{aid}/scores/', {'scores': [{'registration_id': rid, 'score': score}]})
        self.assertEqual(put('15.5').json()['saved'], 1)
        row = AssessmentResult.objects.get(assessment_id=aid)
        self.assertEqual((str(row.score), row.recorded_by.user.username), ('15.50', 'mulu.t'))
        self.assertEqual(put('15.5').json()['saved'], 0)  # unchanged, nothing logged
        self.assertEqual(put('18').json()['saved'], 1)
        self.assertEqual(self.call('get', f'assessments/{aid}/scores/').json()['scores'], {rid: 18.0})
        for bad in ['21', '-1', 'abc', '', None, '1.234']:
            self.assertEqual(put(bad).status_code, 400, bad)
        self.assertEqual(AssessmentResult.objects.get(assessment_id=aid).score, 18)
        self.assertEqual(AuditLog.objects.filter(action='scores_recorded').count(), 2)

    def test_scores_only_for_students_in_this_course_and_all_or_nothing(self):
        aid = self.new_assessment()
        outsider = Registration.objects.exclude(offering=self.offering).first()
        res = self.call('put', f'assessments/{aid}/scores/', {'scores': [{'registration_id': self.reg_id(), 'score': 5},
                                                                          {'registration_id': str(outsider.pk), 'score': 5}]})
        self.assertEqual(res.status_code, 400)
        self.assertFalse(AssessmentResult.objects.filter(assessment_id=aid).exists())
        for body in [{}, {'scores': []}, {'scores': 'x'}]:
            self.assertEqual(self.call('put', f'assessments/{aid}/scores/', body).status_code, 400)

    def test_withdrawn_students_are_not_in_the_class(self):
        Registration.objects.filter(offering=self.offering).update(registration_status='withdrawn')
        self.assertEqual(self.call('get', f'courses/{self.offering.pk}/').json()['students'], [])

    def test_scored_assessment_cannot_be_deleted_or_shrunk_below_scores(self):
        aid = self.new_assessment()
        self.call('put', f'assessments/{aid}/scores/', {'scores': [{'registration_id': self.reg_id(), 'score': 15}]})
        self.assertEqual(self.call('delete', f'assessments/{aid}/').status_code, 400)
        self.assertEqual(self.call('patch', f'assessments/{aid}/', {'weight': '10'}).status_code, 400)
        self.assertTrue(Assessment.objects.filter(pk=aid).exists())

    def test_closed_period_is_read_only(self):
        aid = self.new_assessment()
        AcademicPeriod.objects.filter(pk=self.offering.academic_period_id).update(status='closed')
        self.assertFalse(self.call('get', f'courses/{self.offering.pk}/').json()['can_edit'])
        self.assertEqual(self.call('put', f'assessments/{aid}/scores/', {'scores': [{'registration_id': self.reg_id(), 'score': 1}]}).status_code, 400)
        self.assertEqual(self.call('post', f'courses/{self.offering.pk}/assessments/', {'title': 'n', 'assessment_type': 'q', 'weight': '1'}).status_code, 400)
        self.assertEqual(self.call('patch', f'assessments/{aid}/', {'title': 'z'}).status_code, 400)
        self.assertEqual(self.call('delete', f'assessments/{aid}/').status_code, 400)

    # --- results ---
    def test_results_are_read_only_and_own_courses_only(self):
        reg = Registration.objects.get(offering=self.offering)
        CourseResult.objects.create(registration=reg, letter_grade='B', grade_points=3, result_status='final', finalized_at=reg.registered_at)
        rows = self.call('get', 'results/').json()
        self.assertEqual([r['course_code'] for r in rows], ['SAMPLE-401'])
        self.assertNotIn('grade_points', rows[0])
        self.assertEqual(self.call('post', 'results/', {}).status_code, 405)
        CourseOffering.objects.filter(pk=self.offering.pk).update(instructor_staff=None)
        self.assertEqual(self.call('get', 'results/').json(), [])

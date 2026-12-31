import json

from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import CourseOffering, ExternalFactor, LecturerAssignment, Student, StudentCourse
from accounts.models import AuditLog, Notification
from accounts.notifications import notify_schedule
from accounts.tests.helpers import PASSWORD
from planning.models import AdviceRecord
from predictions.models import PredictionResult, RiskIndicator

L = '/api/v1/lecturer/'


@override_settings(DEBUG=True)
class Base(TestCase):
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

    def post(self, c, url, body):
        return c.post(url, body, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def course(self, code='SAMPLE-401'):
        return StudentCourse.objects.get(student=self.selam, course_offering__course__course_code=code)


class LecturerTests(Base):
    def test_only_lecturers_reach_these_pages(self):
        for name in ('selam.b', 'abel.k', 'rahel.m'):
            c = self.login(name)
            for path in ('courses/', 'students/', 'history/'):
                self.assertEqual(c.get(L + path).status_code, 403, (name, path))
        self.assertEqual(Client().get(L + 'history/').status_code, 401)

    def test_courses_and_students_of_assigned_offerings(self):
        c = self.login('mulu.t')
        courses = c.get(L + 'courses/').json()['courses']
        self.assertGreaterEqual(len(courses), 5)
        self.assertTrue(all(x['students'] >= 1 for x in courses))
        students = c.get(L + 'students/').json()['students']
        self.assertIn(self.selam.student_number, {s['student_number'] for s in students})
        self.assertIn('full_name', students[0])

    def test_history_has_course_level_items_only(self):
        # a semester-level estimate, selection advice and general advice exist for the student but must not be shown
        self.post(self.login('selam.b'), '/api/v1/students/me/advice/', {'topic': 'workload'})
        self.post(self.login('selam.b'), '/api/v1/students/me/advice/', {'topic': 'course_risk', 'student_course': str(self.course().pk)})
        d = self.login('mulu.t').get(L + 'history/').json()
        kinds = {i['kind'] for i in d['items']}
        self.assertEqual(kinds, {'prediction', 'advice'})
        for i in d['items']:
            self.assertEqual(i['course_code'], 'SAMPLE-401')
        self.assertFalse([i for i in d['items'] if i['kind'] == 'advice' and i['topic'] != 'course_risk'])
        self.assertTrue(all(i['course_code'] for i in d['items']))  # nothing without a course
        self.assertNotIn('3.4', json.dumps([i for i in d['items'] if i['kind'] == 'prediction']))  # the semester GPA estimate

    def test_unshared_external_factor_never_appears(self):
        ExternalFactor.objects.filter(student=self.selam).update(share_with_lecturer=False)
        self.post(self.login('selam.b'), '/api/v1/students/me/advice/', {'topic': 'course_risk', 'student_course': str(self.course().pk)})
        advice = AdviceRecord.objects.get(student=self.selam)
        self.assertTrue(advice.uses_external_factor)
        result = PredictionResult.objects.filter(prediction_request__student_course=self.course()).first()
        RiskIndicator.objects.create(prediction_result=result, feature_name='external_factor_level', direction='raises', contribution=0.2, is_external=True)
        raw = self.login('mulu.t').get(L + 'history/').content.decode()
        for word in ('External factors', 'medium', 'affects your studies', 'external_factor', 'you stated'):
            self.assertNotIn(word, raw, word)
        d = json.loads(raw)
        adv = [i for i in d['items'] if i['kind'] == 'advice'][0]
        self.assertTrue(adv['private_reason'])
        self.assertIn('private reason', adv['private_note'])
        pred = [i for i in d['items'] if i['kind'] == 'prediction'][0]
        self.assertIn({'text': 'A private reason', 'private': True}, pred['indicators'])

    def test_shared_factor_is_shown(self):
        ExternalFactor.objects.filter(student=self.selam).update(share_with_lecturer=True)
        self.post(self.login('selam.b'), '/api/v1/students/me/advice/', {'topic': 'course_risk', 'student_course': str(self.course().pk)})
        adv = [i for i in self.login('mulu.t').get(L + 'history/').json()['items'] if i['kind'] == 'advice'][0]
        self.assertFalse(adv['private_reason'])
        self.assertIn('External factors', adv['advice_text'])

    def test_not_assigned_course_is_refused_and_access_ends_with_the_assignment(self):
        c = self.login('mulu.t')
        offering = self.course().course_offering
        other = CourseOffering.objects.exclude(pk__in=LecturerAssignment.objects.values('course_offering')).first()
        if other is None:
            other = CourseOffering.objects.create(course=offering.course, academic_period=offering.academic_period, section='Z')
        for path in ('history/', 'students/'):
            self.assertEqual(c.get(L + path + f'?course={other.pk}').status_code, 404, path)
            self.assertEqual(c.get(L + path + '?course=nope').status_code, 404, path)
        self.assertTrue(c.get(L + f'history/?course={offering.pk}').json()['items'])
        LecturerAssignment.objects.filter(course_offering=offering).delete()
        self.assertEqual(c.get(L + f'history/?course={offering.pk}').status_code, 404)
        self.assertEqual([i for i in c.get(L + 'history/').json()['items'] if i['course_code'] == 'SAMPLE-401'], [])
        self.assertNotIn('SAMPLE-401', [x['course_code'] for x in c.get(L + 'courses/').json()['courses']])

    def test_every_view_of_a_student_history_is_recorded(self):
        AuditLog.objects.filter(action='lecturer_viewed_history').delete()
        self.login('mulu.t').get(L + 'history/')
        entry = AuditLog.objects.get(action='lecturer_viewed_history')
        self.assertEqual((entry.entity_type, entry.entity_id, entry.user.email), ('Student', self.selam.pk, 'mulu.t@example.test'))
        self.login('mulu.t').get(L + 'history/?student=nobody-like-this')
        self.assertEqual(AuditLog.objects.filter(action='lecturer_viewed_history').count(), 1)  # nothing shown, nothing recorded

    def test_filters(self):
        c = self.login('mulu.t')
        self.assertTrue(c.get(L + 'history/?risk=at_risk').json()['items'])
        self.assertEqual(c.get(L + 'history/?risk=not_at_risk').json()['items'], [])
        self.assertEqual(c.get(L + 'history/?risk=maybe').status_code, 400)
        self.assertTrue(c.get(L + 'history/?section=A').json()['items'])
        self.assertEqual(c.get(L + 'history/?section=B').json()['items'], [])
        self.assertTrue(c.get(L + 'history/?student=Selam').json()['items'])
        self.assertTrue(c.get(L + f'history/?student={self.selam.student_number}').json()['items'])
        self.assertEqual(c.get(L + 'history/?student=Yonas').json()['items'], [])


class StudentHistoryTests(Base):
    H = '/api/v1/students/me/history/'

    def test_each_type_and_own_records_only(self):
        c = self.login('selam.b')
        self.post(c, '/api/v1/students/me/advice/', {'topic': 'workload'})
        self.assertTrue(c.get(self.H + '?type=predictions').json()['items'])
        self.assertEqual(len(c.get(self.H + '?type=advice').json()['items']), 1)
        self.assertEqual(c.get(self.H + '?type=selection').json()['items'], [])
        other = self.login('yonas.g')
        self.assertEqual(other.get(self.H + '?type=advice').json()['items'], [])
        self.assertEqual(other.get(self.H + '?type=predictions').json()['items'], [])

    def test_validation_period_and_roles(self):
        c = self.login('selam.b')
        self.assertEqual(c.get(self.H + '?type=grades').status_code, 400)
        self.assertEqual(c.get(self.H + '?period=nope').status_code, 400)
        period = c.get(self.H).json()['periods'][0]['id']
        self.assertEqual(c.get(self.H + f'?type=predictions&period={period}').status_code, 200)
        for name in ('mulu.t', 'abel.k', 'rahel.m'):
            self.assertEqual(self.login(name).get(self.H).status_code, 403)
        self.assertEqual(Client().get(self.H).status_code, 401)


class NotificationCreationTests(Base):
    def test_new_advice_notifies_the_student_without_its_content(self):
        Notification.objects.all().delete()
        self.post(self.login('selam.b'), '/api/v1/students/me/advice/', {'topic': 'workload'})
        n = Notification.objects.get(student=self.selam, notification_type='advice')
        self.assertNotIn('credit', n.message)

    def test_schedule_change_notifies_only_registered_students(self):
        Notification.objects.all().delete()
        offering = self.course().course_offering
        notify_schedule([offering], 'The timetable for SAMPLE-401 was updated.')
        self.assertEqual(list(Notification.objects.values_list('student__user__email', 'notification_type')), [('selam.b@example.test', 'schedule')])


class StaffAreRefusedEverywhereTests(Base):
    """Brief: registrar and head can read no student data, prediction or advice; a lecturer reaches students only through the
    lecturer endpoints."""

    def student_routes(self):
        import uuid
        from django.urls import URLPattern, URLResolver, get_resolver

        def walk(patterns, prefix=''):
            for p in patterns:
                route = prefix + str(p.pattern)
                if isinstance(p, URLResolver):
                    yield from walk(p.url_patterns, route)
                elif isinstance(p, URLPattern):
                    yield route

        out = []
        for r in walk(get_resolver().url_patterns):
            if r.startswith(('api/v1/students/', 'api/v1/study-plan-items/', 'api/v1/notifications/')):
                out.append('/' + __import__('re').sub(r'<uuid:\w+>', str(uuid.uuid4()), r))
        return out

    def test_registrar_head_and_lecturer_get_403_on_every_student_route(self):
        routes = self.student_routes()
        self.assertGreater(len(routes), 20)
        for name in ('rahel.m', 'abel.k', 'mulu.t'):
            c = self.login(name)
            for url in routes:
                for method in ('get', 'post', 'patch', 'delete'):
                    res = getattr(c, method)(url, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value) if method != 'get' else c.get(url)
                    self.assertEqual(res.status_code, 403, (name, method, url))

    def test_registrar_and_head_get_403_on_lecturer_routes_and_lecturer_gets_no_student_only_data(self):
        for name in ('rahel.m', 'abel.k'):
            c = self.login(name)
            for path in ('courses/', 'students/', 'history/'):
                self.assertEqual(c.get(L + path).status_code, 403)
        # even with a selection request and semester-level history stored, the lecturer payload holds course items only
        self.post(self.login('selam.b'), '/api/v1/students/me/advice/', {'topic': 'workload'})
        d = self.login('mulu.t').get(L + 'history/').json()
        self.assertEqual(set(d), {'items', 'paging', 'note'})
        allowed = {'kind', 'student_id', 'student_number', 'full_name', 'course_code', 'section', 'created_at', 'risk_class',
                   'risk_probability', 'is_early_warning', 'indicators', 'version_label', 'is_sample', 'topic', 'advice_text',
                   'rule_basis', 'private_reason', 'private_note', 'period', 'course_title', 'note'}
        for i in d['items']:
            self.assertLessEqual(set(i), allowed, set(i) - allowed)
            self.assertNotIn('input_snapshot', i)


class PagingTests(Base):
    """NFR-08: lists are returned a page at a time."""

    def test_history_and_notifications_are_paged(self):
        from accounts.models import Notification
        for i in range(25):
            Notification.objects.create(student=self.selam, message=f'n{i}', notification_type='advice')
        c = self.login('selam.b')
        d = c.get('/api/v1/notifications/?page_size=10').json()
        self.assertEqual((len(d['notifications']), d['paging']['pages'], d['paging']['page']), (10, d['paging']['total'] // 10 + (d['paging']['total'] % 10 > 0), 1))
        last = c.get(f"/api/v1/notifications/?page_size=10&page={d['paging']['pages']}").json()
        self.assertLessEqual(len(last['notifications']), 10)
        self.assertEqual(c.get('/api/v1/notifications/?page=999&page_size=10').json()['paging']['page'], d['paging']['pages'])  # out of range: last page
        self.assertEqual(c.get('/api/v1/notifications/?page_size=5000').json()['paging']['page_size'], 100)  # capped
        self.assertEqual(c.get('/api/v1/notifications/?page=abc&page_size=x').json()['paging']['page'], 1)
        for t in ('predictions', 'advice', 'selection'):
            self.assertIn('paging', c.get(f'/api/v1/students/me/history/?type={t}').json())
        self.assertIn('paging', c.get('/api/v1/students/me/advice/').json())

    def test_lecturer_history_page_audits_only_the_students_shown(self):
        AuditLog.objects.filter(action='lecturer_viewed_history').delete()
        d = self.login('mulu.t').get(L + 'history/?page_size=1&page=1').json()
        self.assertEqual(len(d['items']), 1)
        self.assertGreaterEqual(d['paging']['total'], 1)
        self.assertEqual(AuditLog.objects.filter(action='lecturer_viewed_history').count(), 1)

    def test_staff_lists_are_paged(self):
        h = self.login('abel.k')
        for url in ('/api/v1/department/curricula/', '/api/v1/department/courses/', '/api/v1/department/offerings/'):
            self.assertIn('paging', h.get(url + '?page_size=2').json(), url)

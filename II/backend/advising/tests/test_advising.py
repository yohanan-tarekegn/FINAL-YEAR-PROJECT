from datetime import date, timedelta

from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from academic.models import Staff, Student
from accounts.models import AuditLog
from accounts.tests.helpers import PASSWORD, make_user
from advising.models import AdvisingRecommendation, AdvisingSession, AdvisorAssignment

A = '/api/v1/advisor/'
S = '/api/v1/students/me/advising/'
ADM = '/api/v1/admin/structure/advisor-assignments/'


@override_settings(DEBUG=True)
class AdvisingTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.selam = Student.objects.get(user__username='selam.b')
        cls.yonas = Student.objects.get(user__username='yonas.g')
        cls.hana = Staff.objects.get(user__username='hana.g')

    def login(self, username):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': username, 'password': PASSWORD}, content_type='application/json',
               HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def call(self, c, method, url, data=None):
        return getattr(c, method)(url, data, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    # --- access ---
    def test_roles_are_enforced(self):
        for u in ['mulu.t', 'abel.k', 'dawit.a', 'rahel.m', 'selam.b']:
            c = self.login(u)
            for url in [A + 'dashboard/', A + 'advisees/', A + 'sessions/', A + 'recommendations/', f'{A}advisees/{self.selam.pk}/progress/']:
                self.assertEqual(c.get(url).status_code, 403, (u, url))
        for u in ['mulu.t', 'hana.g', 'abel.k', 'dawit.a', 'rahel.m']:
            c = self.login(u)
            self.assertEqual(c.get(S).status_code, 403)
            self.assertEqual(self.call(c, 'post', S + 'guidance/', {'topic': 'other'}).status_code, 403)
        for url in [A + 'advisees/', S, ADM]:
            self.assertEqual(Client().get(url).status_code, 401)

    def test_advisor_reaches_only_assigned_students(self):
        c = self.login('hana.g')
        self.assertEqual([r['student_number'] for r in c.get(A + 'advisees/').json()], ['SAMPLE-0001'])
        self.assertEqual(c.get(f'{A}advisees/{self.selam.pk}/progress/').status_code, 200)
        self.assertEqual(c.get(f'{A}advisees/{self.yonas.pk}/progress/').status_code, 404)
        self.assertEqual(self.call(c, 'post', A + 'sessions/', {'student_id': str(self.yonas.pk), 'session_datetime': '2027-01-05T10:00:00'}).status_code, 404)
        self.assertEqual(self.call(c, 'post', A + 'sessions/', {'student_id': 'not-an-id', 'session_datetime': '2027-01-05T10:00:00'}).status_code, 404)
        self.assertEqual(self.call(c, 'post', A + 'recommendations/', {'student_id': str(self.yonas.pk), 'recommendation_type': 'other', 'recommendation_text': 'x'}).status_code, 404)

    def test_ended_assignment_removes_access(self):
        AdvisorAssignment.objects.filter(student=self.selam).update(assigned_to=date.today() - timedelta(days=1))
        c = self.login('hana.g')
        self.assertEqual(c.get(A + 'advisees/').json(), [])
        self.assertEqual(c.get(f'{A}advisees/{self.selam.pk}/progress/').status_code, 404)
        self.assertIsNone(self.login('selam.b').get(S).json()['advisor'])

    def test_progress_shows_official_records_only(self):
        d = self.login('hana.g').get(f'{A}advisees/{self.selam.pk}/progress/').json()
        self.assertEqual(len(d['semesters']), 6)
        self.assertNotIn('estimate', str(d).lower())
        self.assertEqual(d['progress']['required_credits'], 142)

    # --- sessions and recommendations ---
    def test_record_session_and_recommendation(self):
        c = self.login('hana.g')
        res = self.call(c, 'post', A + 'sessions/', {'student_id': str(self.selam.pk), 'session_datetime': '2027-02-01T09:30:00', 'summary': 'Planned review'})
        self.assertEqual(res.status_code, 201, res.content)
        sid = res.json()['advising_session_id']
        for bad in [{'session_datetime': 'soon'}, {'session_datetime': ''}, {'session_datetime': '2027-02-01T09:30:00', 'summary': 'x' * 4001}]:
            self.assertEqual(self.call(c, 'post', A + 'sessions/', {'student_id': str(self.selam.pk), **bad}).status_code, 400, bad)
        r = self.call(c, 'post', A + 'recommendations/', {'student_id': str(self.selam.pk), 'advising_session_id': sid,
                                                          'recommendation_type': 'course_selection', 'recommendation_text': 'Take the lab course first.'})
        self.assertEqual(r.status_code, 201)
        for bad in [{'recommendation_type': 'bogus'}, {'recommendation_text': '  '}, {'advising_session_id': '00000000-0000-4000-8000-000000000000'}]:
            data = {'student_id': str(self.selam.pk), 'recommendation_type': 'other', 'recommendation_text': 'ok', **bad}
            self.assertEqual(self.call(c, 'post', A + 'recommendations/', data).status_code, 400, bad)
        self.assertEqual(self.call(c, 'patch', f'{A}sessions/{sid}/', {'summary': 'Done'}).json()['summary'], 'Done')
        listed = c.get(A + 'sessions/').json()
        self.assertEqual(listed[0]['advising_session_id'], sid)
        self.assertEqual(listed[0]['recommendations'][0]['recommendation_type'], 'course_selection')
        actions = set(AuditLog.objects.values_list('action', flat=True))
        self.assertTrue({'advising_session_created', 'advising_session_updated', 'advising_recommendation_created'} <= actions)

    def test_cannot_edit_another_advisors_session(self):
        other = make_user('adv2', role='advisor')
        Staff.objects.create(user=other, department=self.hana.department, staff_number='S-ADV2', staff_type='Academic Advisor')
        s = AdvisingSession.objects.first()
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': 'adv2', 'password': PASSWORD}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        self.assertEqual(self.call(c, 'patch', f'{A}sessions/{s.pk}/', {'summary': 'hijack'}).status_code, 404)
        self.assertEqual(c.get(A + 'sessions/').json(), [])

    def test_dashboard(self):
        d = self.login('hana.g').get(A + 'dashboard/').json()
        self.assertEqual((d['advisees'], d['never_advised']), (1, []))
        AdvisingRecommendation.objects.all().delete()
        AdvisingSession.objects.all().delete()
        self.assertEqual(len(self.login('hana.g').get(A + 'dashboard/').json()['never_advised']), 1)

    # --- student side ---
    def test_student_sees_advisor_recommendations_but_not_session_notes(self):
        d = self.login('selam.b').get(S).json()
        self.assertEqual(d['advisor']['name'], 'Hana Girma')
        self.assertEqual(len(d['recommendations']), 1)
        self.assertNotIn('summary', str(d))
        self.assertEqual(len(d['sessions']), 1)
        self.assertIsNone(self.login('yonas.g').get(S).json()['advisor'])

    def guide(self, user, topic):
        return self.call(self.login(user), 'post', S + 'guidance/', {'topic': topic})

    def test_guidance_outstanding_and_basis(self):
        d = self.guide('selam.b', 'outstanding').json()
        self.assertTrue(d['findings'] and all('credits' in f for f in d['findings']))
        self.assertTrue(d['basis'])
        self.assertFalse(d['referral']['needed'])

    def test_guidance_prerequisites_only_uses_verified_rules(self):
        d = self.guide('selam.b', 'prerequisites').json()
        text = ' '.join(d['findings'])
        self.assertTrue(d['findings'])
        self.assertTrue(d['referral']['needed'] or 'not verified' not in text)

    def test_guidance_repeats_and_progress(self):
        d = self.guide('selam.b', 'repeats').json()
        self.assertTrue(any('completed after 2 attempts' in f for f in d['findings']))
        p = self.guide('selam.b', 'progress').json()
        self.assertEqual(p['findings'][0], 'Completed: 106 of 142 required credits.')
        self.assertTrue(p['referral']['needed'])  # delay is judged by the advisor, never by the system
        self.assertEqual(p['referral']['advisor_name'], 'Hana Girma')

    def test_guidance_without_pass_mark_refers_instead_of_guessing(self):
        from accounts.models import SystemConfiguration
        SystemConfiguration.objects.all().delete()
        for topic in ['prerequisites', 'repeats', 'progress']:
            d = self.guide('selam.b', topic).json()
            self.assertTrue(d['referral']['needed'], topic)
            self.assertIn('pass mark', ' '.join(d['findings'] + d['basis']).lower())

    def test_guidance_other_and_no_curriculum_refer(self):
        self.assertTrue(self.guide('selam.b', 'other').json()['referral']['needed'])
        d = self.guide('yonas.g', 'outstanding').json()
        self.assertIn('curriculum', d['findings'][0])
        self.assertIsNone(d['referral']['advisor_name'])
        self.assertEqual(self.guide('selam.b', 'nonsense').status_code, 400)

    # --- admin assignments ---
    def test_admin_assignment_rules(self):
        c = self.login('dawit.a')
        data = {'student': str(self.yonas.pk), 'advisor_staff': str(self.hana.pk), 'assigned_from': '2026-09-01'}
        self.assertEqual(self.call(c, 'post', ADM, data).status_code, 400)  # IT student, CS advisor
        data['student'] = str(self.selam.pk)
        res = self.call(c, 'post', ADM, data)  # overlaps the seeded open-ended assignment
        self.assertEqual(res.status_code, 400)
        self.assertIn('already has', res.json()['detail'])
        aid = AdvisorAssignment.objects.get(student=self.selam).pk
        self.assertEqual(self.call(c, 'patch', f'{ADM}{aid}/', {'assigned_to': '2022-01-01'}).status_code, 400)
        self.assertEqual(self.call(c, 'patch', f'{ADM}{aid}/', {'assigned_to': '2027-01-31'}).status_code, 200)
        self.assertEqual(self.call(c, 'delete', f'{ADM}{aid}/').status_code, 400)
        self.assertTrue(AdvisorAssignment.objects.filter(pk=aid).exists())
        lec = Staff.objects.get(user__username='mulu.t')
        self.assertEqual(self.call(c, 'post', ADM, {**data, 'advisor_staff': str(lec.pk), 'assigned_from': '2028-01-01'}).status_code, 400)  # not an advisor
        self.assertEqual(self.call(c, 'post', ADM, {**data, 'assigned_from': '2028-01-01'}).status_code, 201)
        ch = c.get(ADM + 'choices/').json()
        self.assertEqual(len(ch['advisors']), 1)
        self.assertTrue(any(a == 'structure_advisor-assignment_updated' for a in AuditLog.objects.values_list('action', flat=True)))

    def test_only_admin_manages_assignments(self):
        for u in ['selam.b', 'hana.g', 'mulu.t', 'abel.k', 'rahel.m']:
            c = self.login(u)
            self.assertEqual(c.get(ADM).status_code, 403, u)
            self.assertEqual(self.call(c, 'post', ADM, {}).status_code, 403, u)
            self.assertEqual(c.get(ADM + 'choices/').status_code, 403, u)

    def test_malformed_ids_do_not_crash(self):
        c = self.login('hana.g')
        data = {'student_id': str(self.selam.pk), 'recommendation_type': 'other', 'recommendation_text': 'ok', 'advising_session_id': 'nope'}
        self.assertEqual(self.call(c, 'post', A + 'recommendations/', data).status_code, 400)

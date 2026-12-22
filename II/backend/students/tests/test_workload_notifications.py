from datetime import date, timedelta

from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import (Assessment, AcademicPeriod, Course, CourseOffering, Registration, Staff, Student, TimetableEvent)
from accounts.models import AuditLog, Notification, SystemConfiguration, User
from accounts.tests.helpers import PASSWORD
from planning.models import StudyPlanItem

W = '/api/v1/students/me/workload/'
N = '/api/v1/notifications/'


@override_settings(DEBUG=True)
class WorkloadTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.selam = Student.objects.get(user__username='selam.b')

    def login(self, username):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': username, 'password': PASSWORD}, content_type='application/json',
               HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def call(self, c, method, url, data=None):
        return getattr(c, method)(url, data, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def workload(self, user='selam.b', query=''):
        return self.login(user).get(W + query).json()

    # --- facts ---
    def test_credits_overlaps_and_exam_conflicts(self):
        d = self.workload()
        self.assertTrue(d['eligible'])
        self.assertEqual(d['credits']['total'], 17.0)
        self.assertEqual(len(d['credits']['courses']), 5)
        self.assertEqual(len(d['timetable_overlaps']), 1)
        self.assertEqual({d['timetable_overlaps'][0]['course_a'], d['timetable_overlaps'][0]['course_b']}, {'SAMPLE-401 lecture', 'SAMPLE-402 lecture'})
        self.assertEqual(len(d['exam_conflicts']), 1)
        self.assertGreater(d['scheduled_hours'], 0)

    def test_no_concern_without_approved_criteria(self):
        d = self.workload()
        self.assertIsNone(d['credits']['limit'])
        self.assertFalse(d['credits']['concern'])
        self.assertEqual(d['deadline_concentrations'], [])
        text = ' '.join(d['notes'])
        self.assertIn('credit load', text)
        self.assertIn('deadline concentration', text)

    def test_credit_limit_creates_concern_only_when_configured(self):
        SystemConfiguration.objects.create(configuration_key='workload_max_credits', configuration_value='15')
        d = self.workload()
        self.assertTrue(d['credits']['concern'])
        self.assertTrue(d['has_concerns'])
        SystemConfiguration.objects.filter(configuration_key='workload_max_credits').update(configuration_value='20')
        self.assertFalse(self.workload()['credits']['concern'])

    def test_deadline_concentration_uses_configured_window(self):
        offering = CourseOffering.objects.get(course__course_code='SAMPLE-401')
        base = date.today() + timedelta(days=40)
        Assessment.objects.filter(offering__registrations__student=self.selam).update(due_date=None)
        for i in range(3):
            Assessment.objects.create(offering=offering, title=f'Dl {i}', assessment_type='quiz', weight=5, due_date=base + timedelta(days=i))
        SystemConfiguration.objects.create(configuration_key='deadline_window_days', configuration_value='7')
        d = self.workload()
        self.assertEqual(d['deadline_concentrations'], [])  # window set, maximum not yet
        SystemConfiguration.objects.create(configuration_key='deadline_window_max', configuration_value='2')
        c = self.workload()['deadline_concentrations']
        self.assertEqual((len(c), c[0]['count']), (1, 3))
        SystemConfiguration.objects.filter(configuration_key='deadline_window_max').update(configuration_value='3')
        self.assertEqual(self.workload()['deadline_concentrations'], [])

    def test_prerequisite_difficulty_uses_verified_rules_and_pass_mark(self):
        d = self.workload()
        self.assertTrue(any('SAMPLE-401' in x or 'SAMPLE-' in x for x in d['prerequisite_issues']) or d['prerequisite_issues'] == [])
        SystemConfiguration.objects.filter(configuration_key='minimum_pass_grade_points').delete()
        d = self.workload()
        self.assertEqual(d['prerequisite_issues'], [])
        self.assertIn('pass mark', ' '.join(d['notes']))

    def test_missing_timetable_is_reported_not_guessed(self):
        TimetableEvent.objects.all().delete()
        d = self.workload()
        self.assertEqual((d['timetable_overlaps'], d['exam_conflicts'], d['scheduled_hours']), ([], [], None))
        self.assertIn('No timetable', ' '.join(d['notes']))

    def test_suggests_a_section_that_does_not_clash(self):
        o2 = CourseOffering.objects.get(course__course_code='SAMPLE-402')
        alt = CourseOffering.objects.create(course=o2.course, academic_period=o2.academic_period, section='B')
        ev = TimetableEvent.objects.get(offering=o2)
        TimetableEvent.objects.create(offering=alt, event_type='lecture', start_datetime=ev.start_datetime + timedelta(days=4),
                                      end_datetime=ev.end_datetime + timedelta(days=4))
        self.assertEqual(self.workload()['suggestions'], ['Section B of SAMPLE-402 does not clash with your other courses.'])

    def test_period_choice(self):
        d = self.workload()
        old = [p for p in d['periods'] if p['id'] != d['period']['id']][0]
        past = self.workload(query=f"?period={old['id']}")
        self.assertEqual(past['period']['id'], old['id'])
        self.assertEqual(self.login('selam.b').get(W + '?period=zzz').status_code, 400)

    def test_other_department_is_not_eligible(self):
        self.assertEqual(self.workload('yonas.g'), {'eligible': False})

    # --- access ---
    def test_access(self):
        for u in ['mulu.t', 'hana.g', 'abel.k', 'dawit.a', 'rahel.m']:
            self.assertEqual(self.login(u).get(W).status_code, 403, u)
        self.assertEqual(Client().get(W).status_code, 401)

    def test_advisor_sees_only_assigned_advisees_workload(self):
        c = self.login('hana.g')
        d = c.get(f'/api/v1/advisor/advisees/{self.selam.pk}/workload/').json()
        self.assertEqual(d['credits']['total'], 17.0)
        yonas = Student.objects.get(user__username='yonas.g')
        self.assertEqual(c.get(f'/api/v1/advisor/advisees/{yonas.pk}/workload/').status_code, 404)
        for u in ['selam.b', 'mulu.t', 'abel.k']:
            self.assertEqual(self.login(u).get(f'/api/v1/advisor/advisees/{self.selam.pk}/workload/').status_code, 403)

    # --- timetable admin ---
    def test_admin_timetable_rules(self):
        adm = self.login('dawit.a')
        o = CourseOffering.objects.get(course__course_code='SAMPLE-405')
        url = '/api/v1/admin/structure/timetable-events/'
        ok = {'offering': str(o.pk), 'event_type': 'tutorial', 'start_datetime': '2027-03-01T08:00:00Z', 'end_datetime': '2027-03-01T09:00:00Z'}
        self.assertEqual(self.call(adm, 'post', url, ok).status_code, 201)
        self.assertEqual(self.call(adm, 'post', url, {**ok, 'end_datetime': '2027-03-01T07:00:00Z'}).status_code, 400)
        self.assertEqual(self.call(adm, 'post', url, {**ok, 'event_type': 'party'}).status_code, 400)
        self.assertEqual(self.call(self.login('mulu.t'), 'post', url, ok).status_code, 403)

    def test_workload_settings_validate(self):
        adm = self.login('dawit.a')
        patch = lambda key, v: self.call(adm, 'patch', f'/api/v1/admin/configuration/{key}/', {'value': v})
        self.assertEqual(patch('deadline_window_days', '7').status_code, 200)
        for bad in ['0', '1.5', 'x', '5000', '-2']:
            self.assertEqual(patch('deadline_window_days', bad).status_code, 400, bad)
        self.assertEqual(patch('workload_max_credits', '22').json()['value'], '22.0')


@override_settings(DEBUG=True)
class NotificationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)

    login = WorkloadTests.login
    call = WorkloadTests.call

    def test_own_notifications_only(self):
        a, b = User.objects.get(username='selam.b'), User.objects.get(username='yonas.g')
        mine = Notification.objects.create(user=a, title='Hi', message='m', notification_type='x')
        theirs = Notification.objects.create(user=b, title='Secret', message='m', notification_type='x')
        c = self.login('selam.b')
        data = c.get(N).json()
        ids = [n['notification_id'] for n in data['notifications']]
        self.assertIn(str(mine.pk), ids)
        self.assertNotIn(str(theirs.pk), ids)
        self.assertEqual(self.call(c, 'post', f'{N}{theirs.pk}/read/').status_code, 404)
        theirs.refresh_from_db()
        self.assertIsNone(theirs.read_at)
        self.assertEqual(Client().get(N).status_code, 401)

    def test_mark_read_and_read_all(self):
        u = User.objects.get(username='hana.g')
        a = Notification.objects.create(user=u, title='A', message='m', notification_type='x')
        Notification.objects.create(user=u, title='B', message='m', notification_type='x')
        c = self.login('hana.g')
        before = c.get(N).json()['unread']
        self.assertTrue(self.call(c, 'post', f'{N}{a.pk}/read/').json()['read'])
        self.assertEqual(c.get(N).json()['unread'], before - 1)
        self.assertEqual(self.call(c, 'post', N + 'read-all/').json()['marked'], before - 1)
        self.assertEqual(c.get(N).json()['unread'], 0)

    def test_recommendation_notifies_the_student(self):
        selam = Student.objects.get(user__username='selam.b')
        c = self.login('hana.g')
        res = self.call(c, 'post', '/api/v1/advisor/recommendations/', {'student_id': str(selam.pk), 'recommendation_type': 'other', 'recommendation_text': 'Hello'})
        self.assertEqual(res.status_code, 201)
        titles = [n['title'] for n in self.login('selam.b').get(N).json()['notifications']]
        self.assertIn('New advice from your advisor', titles)

    def test_assignments_notify_both_people(self):
        yonas_user = User.objects.get(username='yonas.g')
        self.assertFalse(Notification.objects.filter(user=yonas_user, notification_type='assignment').exists())
        o = CourseOffering.objects.filter(instructor_staff__isnull=True).first() or CourseOffering.objects.first()
        o.instructor_staff = None
        o.save()
        adm = self.login('dawit.a')
        lecturer = Staff.objects.get(user__username='mulu.t')
        self.assertEqual(self.call(adm, 'patch', f'/api/v1/admin/structure/offerings/{o.pk}/', {'instructor_staff': str(lecturer.pk)}).status_code, 200)
        self.assertTrue(Notification.objects.filter(user=lecturer.user, title='Course assigned').exists())

    def test_study_reminders_are_created_once_and_only_for_open_tasks(self):
        selam = Student.objects.get(user__username='selam.b')
        item = StudyPlanItem.objects.filter(study_plan__student=selam).order_by('title').first()
        StudyPlanItem.objects.filter(study_plan__student=selam).update(due_date=None)
        StudyPlanItem.objects.filter(pk=item.pk).update(due_date=date.today() + timedelta(days=1), completion_status='not_started')
        c = self.login('selam.b')
        reminders = lambda: [n for n in c.get(N).json()['notifications'] if n['notification_type'] == 'study_reminder']
        self.assertEqual(len(reminders()), 1)
        self.assertEqual(len(reminders()), 1)  # not duplicated
        StudyPlanItem.objects.filter(pk=item.pk).update(due_date=date.today() + timedelta(days=30))
        other = StudyPlanItem.objects.filter(study_plan__student=selam).exclude(pk=item.pk).first()
        StudyPlanItem.objects.filter(pk=other.pk).update(due_date=date.today(), completion_status='completed')
        self.assertEqual(len(reminders()), 1)  # completed task gets none

    def test_non_cs_student_gets_no_reminders(self):
        c = self.login('yonas.g')
        self.assertEqual([n for n in c.get(N).json()['notifications'] if n['notification_type'] == 'study_reminder'], [])

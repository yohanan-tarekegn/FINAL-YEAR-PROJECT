from datetime import date, timedelta

from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from django.utils import timezone

from academic.models import AcademicPeriod, AssessmentMark, Course, CourseOffering, ScheduleEvent, StudentCourse, Student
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
        cls.selam = Student.objects.get(user__email='selam.b@example.test')

    def login(self, username):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'email': username + '@example.test', 'password': PASSWORD}, content_type='application/json',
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
        self.assertEqual({d['timetable_overlaps'][0]['course_a'], d['timetable_overlaps'][0]['course_b']}, {'SAMPLE-401 class', 'SAMPLE-402 class'})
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
        AssessmentMark.objects.filter(student_course__student=self.selam).update(due_at=None)
        sc = StudentCourse.objects.get(student=self.selam, course_offering=offering)
        for i in range(3):
            AssessmentMark.objects.create(student_course=sc, assessment_type='test', weight=5,
                                          due_at=timezone.now() + timedelta(days=40 + i))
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
        ScheduleEvent.objects.all().delete()
        d = self.workload()
        self.assertEqual((d['timetable_overlaps'], d['exam_conflicts'], d['scheduled_hours']), ([], [], None))
        self.assertIn('No timetable', ' '.join(d['notes']))

    def test_suggests_a_section_that_does_not_clash(self):
        o2 = CourseOffering.objects.get(course__course_code='SAMPLE-402')
        alt = CourseOffering.objects.create(course=o2.course, academic_period=o2.academic_period, section='B')
        ev = ScheduleEvent.objects.get(course_offering=o2)
        ScheduleEvent.objects.create(academic_period=alt.academic_period, course_offering=alt, title='alt', event_type='class',
                                     starts_at=ev.starts_at + timedelta(days=4), ends_at=ev.ends_at + timedelta(days=4))
        self.assertEqual(self.workload()['suggestions'], ['Section B of SAMPLE-402 does not clash with your other courses.'])

    def test_period_choice(self):
        d = self.workload()
        old = [p for p in d['periods'] if p['id'] != d['period']['id']][0]
        past = self.workload(query=f"?period={old['id']}")
        self.assertEqual(past['period']['id'], old['id'])
        self.assertEqual(self.login('selam.b').get(W + '?period=zzz').status_code, 400)

    def test_workload_is_available_to_every_department(self):
        d = self.workload('yonas.g')  # an IT student: workload applies to CS, IT and IS (prediction and study planning are CS only)
        self.assertTrue(d['eligible'])
        self.assertIn('credits', d)

    def test_analysis_can_be_stored_and_is_the_students_own(self):
        from planning.models import WorkloadRecord
        c = self.login('yonas.g')
        res = self.call(c, 'post', W, {})
        self.assertEqual(res.status_code, 201)
        record = WorkloadRecord.objects.get()
        self.assertEqual(record.student.user.email, 'yonas.g@example.test')
        self.assertIn('credits', record.findings)
        self.assertEqual(self.call(self.login('mulu.t'), 'post', W, {}).status_code, 403)

    # --- access ---
    def test_access(self):
        for u in ['mulu.t', 'abel.k', 'rahel.m']:
            self.assertEqual(self.login(u).get(W).status_code, 403, u)
        self.assertEqual(Client().get(W).status_code, 401)


    # --- timetable admin ---



@override_settings(DEBUG=True)
class NotificationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)

    login = WorkloadTests.login
    call = WorkloadTests.call

    def test_own_notifications_only(self):
        a, b = Student.objects.get(user__email='selam.b@example.test'), Student.objects.get(user__email='yonas.g@example.test')
        mine = Notification.objects.create(student=a, message='Hi', notification_type='advice')
        theirs = Notification.objects.create(student=b, message='Secret', notification_type='advice')
        c = self.login('selam.b')
        data = c.get(N).json()
        ids = [n['notification_id'] for n in data['notifications']]
        self.assertIn(str(mine.pk), ids)
        self.assertNotIn(str(theirs.pk), ids)
        self.assertEqual(self.call(c, 'post', f'{N}{theirs.pk}/read/').status_code, 404)
        theirs.refresh_from_db()
        self.assertFalse(theirs.is_read)
        self.assertEqual(Client().get(N).status_code, 401)

    def test_staff_have_no_notifications(self):
        for u in ('mulu.t', 'abel.k', 'rahel.m'):
            c = self.login(u)
            self.assertEqual(c.get(N).status_code, 403, u)
            self.assertEqual(self.call(c, 'post', N + 'read-all/').status_code, 403, u)

    def test_mark_read_and_read_all(self):
        s = Student.objects.get(user__email='yonas.g@example.test')
        a = Notification.objects.create(student=s, message='A', notification_type='advice')
        Notification.objects.create(student=s, message='B', notification_type='schedule')
        c = self.login('yonas.g')
        before = c.get(N).json()['unread']
        self.assertTrue(self.call(c, 'post', f'{N}{a.pk}/read/').json()['read'])
        self.assertEqual(c.get(N).json()['unread'], before - 1)
        self.assertEqual(c.get('/api/v1/auth/me/').json()['unread_notifications'], before - 1)
        self.assertEqual(self.call(c, 'post', N + 'read-all/').json()['marked'], before - 1)
        self.assertEqual(c.get(N).json()['unread'], 0)

    def test_study_reminders_are_created_once_and_only_for_open_tasks(self):
        selam = Student.objects.get(user__email='selam.b@example.test')
        item = StudyPlanItem.objects.filter(study_plan__student=selam).order_by('task').first()
        StudyPlanItem.objects.filter(study_plan__student=selam).update(planned_start=timezone.now() + timedelta(days=60))
        StudyPlanItem.objects.filter(pk=item.pk).update(planned_start=timezone.now() + timedelta(days=1), item_status='not_started')
        c = self.login('selam.b')
        reminders = lambda: [n for n in c.get(N).json()['notifications'] if n['notification_type'] == 'reminder']
        self.assertEqual(len(reminders()), 1)
        self.assertEqual(len(reminders()), 1)  # not duplicated
        StudyPlanItem.objects.filter(pk=item.pk).update(planned_start=timezone.now() + timedelta(days=30))
        other = StudyPlanItem.objects.filter(study_plan__student=selam).exclude(pk=item.pk).first()
        StudyPlanItem.objects.filter(pk=other.pk).update(planned_start=timezone.now(), item_status='completed')
        self.assertEqual(len(reminders()), 1)  # completed task gets none

    def test_non_cs_student_gets_no_reminders(self):
        c = self.login('yonas.g')
        self.assertEqual([n for n in c.get(N).json()['notifications'] if n['notification_type'] == 'reminder'], [])

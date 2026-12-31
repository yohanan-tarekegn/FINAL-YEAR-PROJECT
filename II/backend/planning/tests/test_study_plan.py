from datetime import date, datetime, time, timedelta

from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from django.utils import timezone

from academic.models import AcademicPeriod, AssessmentMark, CourseOffering, Student, StudentCourse
from accounts.tests.helpers import PASSWORD
from planning import scheduler
from planning.models import StudyAvailability, StudyPlan, StudyPlanItem

P = '/api/v1/students/me/study-plan/'


class Slot:
    def __init__(self, day, a, b):
        self.day_of_week, self.start_time, self.end_time = day, time(*a), time(*b)


class Item:
    def __init__(self, title, minutes, due=None, status='not_started', planned_start=None, planned_end=None, pk=None):
        self.pk, self.title, self.estimated_minutes, self.due_date = pk or title, title, minutes, due
        self.completion_status, self.planned_start, self.planned_end = status, planned_start, planned_end


MON = date(2030, 1, 7)  # a Monday
EARLY = timezone.make_aware(datetime(2030, 1, 7, 0, 0))


class SchedulerTests(TestCase):
    def run_it(self, items, slots, today=MON):
        return scheduler.analyse(items, slots, today=today, now=timezone.make_aware(datetime.combine(today, time(0, 0))))

    def test_fills_earliest_deadline_first_and_splits_across_slots(self):
        slots = [Slot(1, (9, 0), (10, 0)), Slot(2, (9, 0), (10, 0))]
        r = self.run_it([Item('B', 30, MON + timedelta(days=5)), Item('A', 90, MON + timedelta(days=2))], slots)
        self.assertEqual([(b['title'], b['date'], b['minutes']) for b in r['blocks'][:3]],
                         [('A', MON, 60), ('A', MON + timedelta(days=1), 30), ('B', MON + timedelta(days=1), 30)])
        self.assertEqual(r['problems'], [])

    def test_detects_unmet_deadline_and_overload(self):
        slots = [Slot(1, (9, 0), (10, 0))]  # one hour a week
        r = self.run_it([Item('Big', 180, MON + timedelta(days=3))], slots)
        kinds = {p['kind'] for p in r['problems']}
        self.assertIn('late', kinds)
        self.assertEqual(r['overloaded_periods'][0]['shortfall_minutes'], 120)

    def test_missing_duration_overdue_and_no_availability(self):
        r = self.run_it([Item('NoTime', None), Item('Old', 30, MON - timedelta(days=1))], [])
        kinds = {p['kind'] for p in r['problems']}
        self.assertTrue({'missing_duration', 'overdue', 'no_availability'} <= kinds)
        self.assertEqual(r['blocks'], [])

    def test_completed_and_cancelled_tasks_are_ignored(self):
        r = self.run_it([Item('Done', 60, MON, status='completed'), Item('Gone', 60, MON, status='cancelled')], [Slot(1, (9, 0), (10, 0))])
        self.assertEqual((r['blocks'], r['problems'], r['outstanding']), ([], [], []))

    def test_does_not_schedule_in_the_past_today(self):
        now = timezone.make_aware(datetime.combine(MON, time(9, 30)))
        r = scheduler.analyse([Item('A', 60)], [Slot(1, (9, 0), (10, 0))], today=MON, now=now)
        self.assertEqual([(b['date'], b['start'], b['minutes']) for b in r['blocks']], [(MON, time(9, 30), 30), (MON + timedelta(days=7), time(9, 0), 30)])
        self.assertEqual(sum(b['minutes'] for b in r['blocks']), 60)

    def test_respects_planned_start(self):
        r = self.run_it([Item('A', 30, planned_start=MON + timedelta(days=7))], [Slot(1, (9, 0), (10, 0))])
        self.assertEqual(r['blocks'][0]['date'], MON + timedelta(days=7))


@override_settings(DEBUG=True)
class StudyPlanApiTests(TestCase):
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

    def setUp(self):
        self.c = self.login('selam.b')

    def test_access(self):
        for u in ['mulu.t', 'abel.k', 'rahel.m']:
            c = self.login(u)
            self.assertEqual(c.get(P).status_code, 403, u)
            self.assertEqual(self.call(c, 'post', P + 'items/', {}).status_code, 403, u)
            self.assertEqual(self.call(c, 'put', P + 'availability/', {}).status_code, 403, u)
        self.assertEqual(Client().get(P).status_code, 401)

    def test_ineligible_department(self):
        c = self.login('yonas.g')
        self.assertEqual(c.get(P).json(), {'eligible': False})
        self.assertEqual(self.call(c, 'post', P + 'items/', {'title': 'x'}).status_code, 403)
        self.assertEqual(self.call(c, 'put', P + 'availability/', {'slots': []}).status_code, 403)

    def test_overview_of_seeded_plan(self):
        d = self.c.get(P).json()
        self.assertTrue(d['eligible'])
        self.assertEqual(len(d['items']), 4)
        self.assertEqual(len(d['courses']), 5)
        self.assertTrue(d['suggestions'] is not None)

    def test_add_item_and_validation(self):
        off = StudentCourse.objects.filter(student=self.selam, course_offering__academic_period__status='published').first().course_offering_id
        ok = {'title': 'Read chapter 4', 'estimated_minutes': 90, 'due_date': str(date.today() + timedelta(days=5)), 'offering': str(off)}
        res = self.call(self.c, 'post', P + 'items/', ok)
        self.assertEqual(res.status_code, 201, res.content)
        self.assertEqual((res.json()['completion_status'], res.json()['course_code'] is not None), ('not_started', True))
        other = CourseOffering.objects.exclude(student_courses__student=self.selam).first()
        for bad in [{'title': ' '}, {'estimated_minutes': 0}, {'estimated_minutes': 'x'}, {'due_date': 'soon'}, {'offering': str(other.pk)},
                    {'planned_start': '2030-02-02', 'planned_end': '2030-02-01'}]:
            self.assertEqual(self.call(self.c, 'post', P + 'items/', {'title': 'T', **bad}).status_code, 400, bad)

    def test_first_item_creates_the_plan(self):
        StudyPlan.objects.filter(student=self.selam).delete()
        self.assertEqual(self.c.get(P).json()['items'], [])
        self.call(self.c, 'post', P + 'items/', {'title': 'First'})
        self.assertEqual(StudyPlan.objects.filter(student=self.selam).count(), 1)

    def test_edit_item_and_status_together_and_final_states(self):
        item = StudyPlanItem.objects.filter(study_plan__student=self.selam, completion_status='not_started').first()
        url = f'/api/v1/study-plan-items/{item.pk}/'
        res = self.call(self.c, 'patch', url, {'title': 'Renamed', 'estimated_minutes': 45})
        self.assertEqual((res.status_code, res.json()['title'], res.json()['estimated_minutes']), (200, 'Renamed', 45))
        self.assertEqual(self.call(self.c, 'patch', url, {'completion_status': 'in_progress', 'title': 'Again'}).json()['completion_status'], 'in_progress')
        self.assertEqual(self.call(self.c, 'patch', url, {'completion_status': 'completed'}).status_code, 200)
        self.assertEqual(self.call(self.c, 'patch', url, {'title': 'After done'}).status_code, 400)  # final
        self.assertEqual(self.call(self.c, 'patch', url, {}).status_code, 400)

    def test_cannot_touch_another_students_item(self):
        item = StudyPlanItem.objects.filter(study_plan__student=self.selam).first()
        other = self.login('yonas.g')
        self.assertEqual(self.call(other, 'patch', f'/api/v1/study-plan-items/{item.pk}/', {'title': 'x'}).status_code, 404)

    def test_availability_roundtrip_and_validation(self):
        slots = [{'day_of_week': 1, 'start_time': '18:00', 'end_time': '20:00'}, {'day_of_week': 3, 'start_time': '09:00', 'end_time': '10:30'}]
        self.assertEqual(self.call(self.c, 'put', P + 'availability/', {'slots': slots}).json(), {'saved': 2})
        d = self.c.get(P).json()
        self.assertEqual([(a['day_of_week'], a['start_time']) for a in d['availability']], [(1, '18:00'), (3, '09:00')])
        self.assertTrue(d['schedule'])
        for bad in [[{'day_of_week': 8, 'start_time': '09:00', 'end_time': '10:00'}], [{'day_of_week': 1, 'start_time': '10:00', 'end_time': '09:00'}],
                    [{'day_of_week': 1, 'start_time': 'x', 'end_time': '09:00'}], [{'day_of_week': 1, 'start_time': '09:00', 'end_time': '11:00'}, {'day_of_week': 1, 'start_time': '10:00', 'end_time': '12:00'}],
                    'nope', [{}]]:
            self.assertEqual(self.call(self.c, 'put', P + 'availability/', {'slots': bad}).status_code, 400, bad)
        self.assertEqual(StudyAvailability.objects.count(), 2)  # a bad request changes nothing
        self.assertEqual(self.call(self.c, 'put', P + 'availability/', {'slots': []}).json(), {'saved': 0})

    def test_study_suggestion_for_upcoming_assessment_and_dedupe(self):
        sc = StudentCourse.objects.filter(student=self.selam, course_offering__academic_period__status='published').first()
        off = sc.course_offering
        due = timezone.localdate() + timedelta(days=4)
        AssessmentMark.objects.create(student_course=sc, assessment_type='mid', weight=10, due_at=timezone.now() + timedelta(days=4))
        sugg = [s for s in self.c.get(P).json()['suggestions'] if s['title'] == 'Prepare for mid']
        self.assertEqual(len(sugg), 1)
        self.assertEqual(sugg[0]['offering_id'], str(off.pk))
        self.call(self.c, 'post', P + 'items/', {'title': 'Prepare', 'offering': str(off.pk), 'due_date': str(due)})
        self.assertEqual([s for s in self.c.get(P).json()['suggestions'] if s['title'] == 'Prepare for mid'], [])

    def test_plan_reports_conflicts(self):
        self.call(self.c, 'put', P + 'availability/', {'slots': [{'day_of_week': date.today().isoweekday(), 'start_time': '23:00', 'end_time': '23:30'}]})
        self.call(self.c, 'post', P + 'items/', {'title': 'Huge', 'estimated_minutes': 3000, 'due_date': str(date.today() + timedelta(days=2))})
        d = self.c.get(P).json()
        self.assertTrue(d['overloaded_periods'])
        self.assertTrue(any(p['kind'] in ('late', 'unscheduled') for p in d['problems']))

from datetime import date, datetime, time, timedelta

from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from academic.models import AssessmentMark, Student, StudentCourse
from accounts.tests.helpers import PASSWORD
from planning import scheduler
from planning.models import StudyAvailability, StudyPlan, StudyPlanItem

P = '/api/v1/students/me/study-plan/'


class Slot:
    def __init__(self, day, a, b):
        self.day_of_week, self.start_time, self.end_time = day, time(*a), time(*b)


class Item:
    def __init__(self, task, minutes, course=None, status='not_started', start=None):
        self.pk, self.task, self.duration_minutes, self.student_course_id = task, task, minutes, course
        self.item_status, self.planned_start = status, start or EARLY


MON = date(2030, 1, 7)  # a Monday
EARLY = timezone.make_aware(datetime(2030, 1, 7, 0, 0))


class SchedulerTests(TestCase):
    def run_it(self, items, slots, deadlines=None, today=MON, at_risk=()):
        return scheduler.analyse(items, slots, deadlines, at_risk, today=today, now=timezone.make_aware(datetime.combine(today, time(0, 0))))

    def test_fills_earliest_assessment_first_and_splits_across_slots(self):
        slots = [Slot(1, (9, 0), (10, 0)), Slot(2, (9, 0), (10, 0))]
        r = self.run_it([Item('B', 30, 'b'), Item('A', 90, 'a')], slots, {'b': MON + timedelta(days=5), 'a': MON + timedelta(days=2)})
        self.assertEqual([(b['title'], b['date'], b['minutes']) for b in r['blocks'][:3]],
                         [('A', MON, 60), ('A', MON + timedelta(days=1), 30), ('B', MON + timedelta(days=1), 30)])
        self.assertEqual(r['problems'], [])

    def test_at_risk_course_goes_first_among_equal_deadlines(self):
        d = {'a': MON + timedelta(days=3), 'b': MON + timedelta(days=3)}
        r = self.run_it([Item('A', 30, 'a'), Item('B', 30, 'b')], [Slot(1, (9, 0), (10, 0))], d, at_risk={'b'})
        self.assertEqual(r['blocks'][0]['title'], 'B')

    def test_detects_unmet_deadline_and_overload(self):
        r = self.run_it([Item('Big', 180, 'a')], [Slot(1, (9, 0), (10, 0))], {'a': MON + timedelta(days=3)})  # one hour a week
        self.assertIn('late', {p['kind'] for p in r['problems']})
        self.assertEqual(r['overloaded_periods'][0]['shortfall_minutes'], 120)

    def test_overdue_and_no_availability(self):
        r = self.run_it([Item('Old', 30, 'a')], [], {'a': MON - timedelta(days=1)})
        self.assertTrue({'overdue', 'no_availability'} <= {p['kind'] for p in r['problems']})
        self.assertEqual(r['blocks'], [])

    def test_completed_and_cancelled_tasks_are_ignored(self):
        r = self.run_it([Item('Done', 60, status='completed'), Item('Gone', 60, status='cancelled')], [Slot(1, (9, 0), (10, 0))])
        self.assertEqual((r['blocks'], r['problems'], r['outstanding']), ([], [], []))

    def test_does_not_schedule_in_the_past_today(self):
        now = timezone.make_aware(datetime.combine(MON, time(9, 30)))
        r = scheduler.analyse([Item('A', 60)], [Slot(1, (9, 0), (10, 0))], today=MON, now=now)
        self.assertEqual([(b['date'], b['start'], b['minutes']) for b in r['blocks']], [(MON, time(9, 30), 30), (MON + timedelta(days=7), time(9, 0), 30)])

    def test_respects_planned_start(self):
        later = timezone.make_aware(datetime.combine(MON + timedelta(days=7), time(8, 0)))
        r = self.run_it([Item('A', 30, start=later)], [Slot(1, (9, 0), (10, 0))])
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

    def test_it_students_have_a_study_plan_and_students_without_a_programme_do_not(self):
        self.assertTrue(self.login('yonas.g').get(P).json()['eligible'])  # v9: study planning for CS, IT and IS
        from academic.models import Student
        Student.objects.filter(user__email='yonas.g@example.test').update(curriculum_version=None)
        c = self.login('yonas.g')
        self.assertEqual(c.get(P).json(), {'eligible': False})
        self.assertEqual(self.call(c, 'post', P + 'items/', {'task': 'x'}).status_code, 403)
        self.assertEqual(self.call(c, 'put', P + 'availability/', {'slots': []}).status_code, 403)

    def test_resting_hours_are_kept_and_a_short_rest_is_warned_about(self):
        res = self.call(self.c, 'put', P + 'availability/', {'resting_hours': 9, 'slots': [{'day_of_week': 1, 'start_time': '06:00', 'end_time': '22:00'}]})
        self.assertEqual(res.status_code, 200, res.content)
        d = self.c.get(P).json()
        self.assertEqual(d['resting_hours'], 9.0)
        self.assertTrue(any('Monday' in w and 'less than the 9 hours of rest' in w for w in d['rest_warnings']))
        self.assertEqual(self.call(self.c, 'put', P + 'availability/', {'resting_hours': 20, 'slots': []}).status_code, 400)
        self.assertEqual(self.call(self.c, 'put', P + 'availability/', {'resting_hours': 'x', 'slots': []}).status_code, 400)
        self.call(self.c, 'put', P + 'availability/', {'resting_hours': 7, 'slots': [{'day_of_week': 1, 'start_time': '08:00', 'end_time': '12:00'}]})
        self.assertEqual(self.c.get(P).json()['rest_warnings'], [])

    def test_overview_of_seeded_plan(self):
        d = self.c.get(P).json()
        self.assertTrue(d['eligible'])
        self.assertEqual(len(d['items']), 4)
        self.assertEqual(len(d['courses']), 5)
        self.assertTrue(d['suggestions'] is not None)

    def my_course(self):
        return StudentCourse.objects.filter(student=self.selam, course_offering__academic_period__status='published').first()

    def test_add_item_and_validation(self):
        sc = self.my_course()
        start = (timezone.now() + timedelta(days=1)).isoformat()
        res = self.call(self.c, 'post', P + 'items/', {'task': 'Read chapter 4', 'duration_minutes': 90, 'planned_start': start, 'student_course': str(sc.pk)})
        self.assertEqual(res.status_code, 201, res.content)
        self.assertEqual((res.json()['item_status'], res.json()['course_code'] is not None), ('not_started', True))
        other = StudentCourse.objects.exclude(student=self.selam).first()
        base = {'task': 'T', 'duration_minutes': 30, 'planned_start': start}
        for bad in [{'task': ' '}, {'duration_minutes': 0}, {'duration_minutes': 'x'}, {'duration_minutes': 5000}, {'planned_start': 'soon'},
                    {'student_course': str(other.pk)}, {'task': 'x' * 201}]:
            self.assertEqual(self.call(self.c, 'post', P + 'items/', {**base, **bad}).status_code, 400, bad)
        self.assertEqual(self.call(self.c, 'post', P + 'items/', {'task': 'No time'}).status_code, 400)

    def test_first_item_creates_the_plan(self):
        StudyPlan.objects.filter(student=self.selam).delete()
        self.assertEqual(self.c.get(P).json()['items'], [])
        res = self.call(self.c, 'post', P + 'items/', {'task': 'First', 'duration_minutes': 30, 'planned_start': timezone.now().isoformat()})
        self.assertEqual(res.status_code, 201)
        self.assertEqual(StudyPlan.objects.filter(student=self.selam).count(), 1)

    def test_edit_item_and_status_together_and_final_states(self):
        item = StudyPlanItem.objects.filter(study_plan__student=self.selam, item_status='not_started').first()
        url = f'/api/v1/study-plan-items/{item.pk}/'
        res = self.call(self.c, 'patch', url, {'task': 'Renamed', 'duration_minutes': 45})
        self.assertEqual((res.status_code, res.json()['task'], res.json()['duration_minutes']), (200, 'Renamed', 45))
        self.assertEqual(self.call(self.c, 'patch', url, {'item_status': 'in_progress', 'task': 'Again'}).json()['item_status'], 'in_progress')
        self.assertEqual(self.call(self.c, 'patch', url, {'item_status': 'completed'}).status_code, 200)
        self.assertEqual(self.call(self.c, 'patch', url, {'task': 'After done'}).status_code, 400)  # final
        self.assertEqual(self.call(self.c, 'patch', url, {}).status_code, 400)

    def test_cannot_touch_another_students_item(self):
        item = StudyPlanItem.objects.filter(study_plan__student=self.selam).first()
        other = self.login('yonas.g')
        self.assertEqual(self.call(other, 'patch', f'/api/v1/study-plan-items/{item.pk}/', {'task': 'x'}).status_code, 404)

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
        sc = self.my_course()
        StudyPlanItem.objects.filter(study_plan__student=self.selam).delete()
        AssessmentMark.objects.create(student_course=sc, assessment_type='mid', weight=10, due_at=timezone.now() + timedelta(days=4))
        sugg = [x for x in self.c.get(P).json()['suggestions'] if x['task'] == 'Prepare for mid']
        self.assertEqual(len(sugg), 1)
        self.assertEqual(sugg[0]['student_course_id'], str(sc.pk))
        self.call(self.c, 'post', P + 'items/', {'task': 'Prepare', 'student_course': str(sc.pk), 'duration_minutes': 60, 'planned_start': timezone.now().isoformat()})
        self.assertEqual([x for x in self.c.get(P).json()['suggestions'] if x['task'] == 'Prepare for mid'], [])

    def test_plan_reports_conflicts(self):
        self.call(self.c, 'put', P + 'availability/', {'slots': [{'day_of_week': date.today().isoweekday(), 'start_time': '23:00', 'end_time': '23:30'}]})
        sc = self.my_course()
        AssessmentMark.objects.create(student_course=sc, assessment_type='mid', weight=10, due_at=timezone.now() + timedelta(days=2))
        self.call(self.c, 'post', P + 'items/', {'task': 'Huge', 'duration_minutes': 1400, 'planned_start': timezone.now().isoformat(), 'student_course': str(sc.pk)})
        d = self.c.get(P).json()
        self.assertTrue(d['overloaded_periods'])
        self.assertTrue(any(p['kind'] in ('late', 'unscheduled') for p in d['problems']))

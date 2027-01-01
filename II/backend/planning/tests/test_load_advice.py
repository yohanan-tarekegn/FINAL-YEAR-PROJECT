"""Workload advice (FR-62 to FR-69, Table 4.7): keep, drop and add suggestions with the checks applied in order."""
import datetime

from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from academic.models import (AcademicPeriod, Course, CourseOffering, CurriculumCourse, Prerequisite, ScheduleEvent, Student, StudentCourse)
from accounts.tests.helpers import PASSWORD
from planning import load_advice
from planning.models import CourseLoadSuggestion, WorkloadRecord

W = '/api/v1/students/me/workload/'


@override_settings(DEBUG=True)
class LoadAdviceTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.selam = Student.objects.get(user__email='selam.b@example.test')
        cls.period = AcademicPeriod.objects.get(status='published')
        cls.version = cls.selam.curriculum_version

    def setUp(self):
        self.period.add_drop_deadline = datetime.date(2026, 9, 21)
        self.period.save()
        self.day = datetime.date(2026, 9, 10)  # the add and drop period is open

    def easy_course(self, code='SAMPLE-E1', label='easy', credits=3, events=True, prerequisite=None, hour=8):
        course = Course.objects.create(course_code=code, title=f'Easy {code}', credit_hours=credits)
        CurriculumCourse.objects.create(curriculum_version=self.version, course=course, year_level=4, semester=1, difficulty_label=label)
        offering = CourseOffering.objects.create(course=course, academic_period=self.period, section='A')
        if events:
            start = timezone.make_aware(datetime.datetime(2026, 10, 5, hour))
            ScheduleEvent.objects.create(academic_period=self.period, course_offering=offering, event_type='class', title='Class',
                                         starts_at=start, ends_at=start + datetime.timedelta(hours=1))
        if prerequisite:
            Prerequisite.objects.create(course=course, prerequisite_course=prerequisite)
        return course

    def run_it(self, day=None):
        return load_advice.analyse(self.selam, self.period, day or self.day)

    def test_drops_the_hard_course_no_later_course_needs_and_adds_an_easy_one(self):
        later = self.easy_course('SAMPLE-501', 'medium', events=False, prerequisite=Course.objects.get(course_code='SAMPLE-401'))
        self.easy_course('SAMPLE-E1')
        out = self.run_it()
        self.assertEqual((out['load_level'], out['outcome']), ('heavy', 'change_suggested'))
        by = {s['course_code']: s['action'] for s in out['suggestions']}
        self.assertEqual(by['SAMPLE-403'], 'drop')  # Compiler Design (401) is needed by a later course, so it stays
        self.assertEqual((by['SAMPLE-401'], by['SAMPLE-E1']), ('keep', 'add'))
        keep = next(s for s in out['suggestions'] if s['course_code'] == 'SAMPLE-401')
        self.assertIn('A later course requires it', keep['reason'])
        self.assertNotIn('SAMPLE-501', by)
        self.assertIn('registration procedure', out['notice'])
        self.assertTrue(later)

    def test_each_failed_check_tries_the_next_course(self):
        passed_pre = Course.objects.create(course_code='SAMPLE-P9', title='Not passed', credit_hours=3)
        self.easy_course('SAMPLE-E2', prerequisite=passed_pre)          # prerequisite not passed
        self.easy_course('SAMPLE-E3', label='hard')                      # not easier
        self.easy_course('SAMPLE-E4', events=False)                      # no published timetable, cannot be checked
        self.easy_course('SAMPLE-E5', label='')                          # no difficulty label
        out = self.run_it()
        self.assertEqual(out['outcome'], 'no_change_possible')
        self.assertIn('study plan', out['advice'])
        self.assertEqual(out['suggestions'], [])
        self.easy_course('SAMPLE-E6')                                    # an acceptable one appears last
        self.assertEqual(self.run_it()['outcome'], 'change_suggested')

    def test_credit_limits_and_overlaps_are_respected(self):
        self.easy_course('SAMPLE-E7', credits=9)
        with self.settings(ACADEMIC_RULES={**__import__('django.conf').conf.settings.ACADEMIC_RULES, 'workload_max_credits': 17}):
            self.assertEqual(self.run_it()['outcome'], 'no_change_possible')  # 17 - 3 + 9 is over the limit
        clash = Course.objects.get(course_code='SAMPLE-402')
        offering = CourseOffering.objects.get(course=clash, academic_period=self.period)
        start = timezone.make_aware(datetime.datetime(2026, 10, 5, 8))
        ScheduleEvent.objects.create(academic_period=self.period, course_offering=offering, event_type='class', title='Class',
                                     starts_at=start, ends_at=start + datetime.timedelta(hours=1))
        self.easy_course('SAMPLE-E8', hour=8)                              # overlaps Computer Graphics at the same hour
        self.assertEqual(self.run_it()['outcome'], 'no_change_possible')

    def test_after_the_add_drop_period_the_advice_is_study_time_only(self):
        self.easy_course('SAMPLE-E9')
        out = self.run_it(datetime.date(2026, 9, 22))
        self.assertEqual((out['outcome'], out['suggestions']), ('period_closed', []))
        self.assertIn('study plan', out['advice'])
        self.period.add_drop_deadline = None
        self.period.save()
        out = self.run_it()
        self.assertEqual(out['outcome'], 'deadline_missing')
        self.assertTrue(any('last day to add or drop' in n for n in out['notes']))

    def test_no_change_when_within_limits(self):
        with self.settings(ACADEMIC_RULES={**__import__('django.conf').conf.settings.ACADEMIC_RULES, 'difficult_courses_max': 2}):
            out = self.run_it()
        self.assertEqual((out['load_level'], out['outcome'], out['suggestions']), ('acceptable', 'no_change_needed', []))

    def test_dropping_a_course_a_later_course_needs_is_warned_about(self):
        for code in ('SAMPLE-401', 'SAMPLE-403'):
            self.easy_course(f'SAMPLE-L{code[-1]}', 'medium', events=False, prerequisite=Course.objects.get(course_code=code))
        self.easy_course('SAMPLE-E10')
        out = self.run_it()
        self.assertTrue(out['warnings'] and 'delay' in out['warnings'][0])

    def test_the_analysis_is_stored_with_suggestions_and_rule_version(self):
        self.easy_course('SAMPLE-E11')
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'email': 'selam.b@example.test', 'password': PASSWORD}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        got = c.get(W).json()
        self.assertIn('course_load', got)
        self.assertIn('registration procedure', got['course_load']['notice'])
        import unittest.mock as mock
        with mock.patch('students.workload.timezone.localdate', return_value=self.day):
            self.assertEqual(c.post(W, {}, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value).status_code, 201)
        record = WorkloadRecord.objects.get()
        self.assertEqual((record.load_level, record.rule_version), ('heavy', 'workload-rules-1'))
        self.assertEqual(set(CourseLoadSuggestion.objects.values_list('action', flat=True)), {'keep', 'drop', 'add'})
        self.assertEqual(StudentCourse.objects.filter(student=self.selam, course_status='dropped').count(), 0)  # the app never drops a course

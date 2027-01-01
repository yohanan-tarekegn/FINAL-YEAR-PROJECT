"""Student data entry and progress (FR-09 to FR-16, FR-53, FR-54): ownership, validation, lifecycle, external-factor privacy."""
import datetime

from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import (AcademicPeriod, AssessmentMark, Course, CourseOffering, CurriculumCourse, ExternalFactor, SemesterResult,
                             Student, StudentCourse)
from accounts.models import AuditLog
from accounts.tests.helpers import PASSWORD, make_user
from predictions.models import PredictionResult

ME = '/api/v1/students/me/'


@override_settings(DEBUG=True)
class EntryBase(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.selam = Student.objects.get(user__email='selam.b@example.test')
        cls.yonas = Student.objects.get(user__email='yonas.g@example.test')

    def login(self, name):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'email': f'{name}@example.test', 'password': PASSWORD}, content_type='application/json',
               HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def call(self, c, method, path, data=None):
        return getattr(c, method)(ME + path, data if data is not None else {}, content_type='application/json',
                                  HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def period(self):
        return AcademicPeriod.objects.get(status='published')

    def new_offering(self, code='SAMPLE-N1', in_curriculum=True, student=None, period=None):
        student = student or self.selam
        course = Course.objects.create(course_code=code, title=f'New {code}', credit_hours=3)
        if in_curriculum:
            CurriculumCourse.objects.create(curriculum_version=student.curriculum_version, course=course, year_level=4, semester=1)
        return CourseOffering.objects.create(course=course, academic_period=period or self.period(), section='B')


class OwnershipTests(EntryBase):
    def test_student_cannot_touch_another_students_entries(self):
        c = self.login('selam.b')
        theirs = StudentCourse.objects.filter(student=self.yonas).first()
        mark = AssessmentMark.objects.create(student_course=theirs, assessment_type='test', weight=10)
        result = SemesterResult.objects.filter(student=self.yonas).first()
        factor = ExternalFactor.objects.create(student=self.yonas, academic_period=self.period(), impact_level=1)
        for method, path, body in [('patch', f'courses/{theirs.pk}/', {'course_status': 'dropped'}), ('delete', f'courses/{theirs.pk}/', None),
                                   ('post', f'courses/{theirs.pk}/marks/', {'assessment_type': 'test', 'weight': 5}),
                                   ('patch', f'marks/{mark.pk}/', {'mark': 1}), ('delete', f'marks/{mark.pk}/', None),
                                   ('patch', f'semester-results/{result.pk}/', {'credits_taken': 1}), ('delete', f'semester-results/{result.pk}/', None),
                                   ('patch', f'external-factors/{factor.pk}/', {'impact_level': 3}), ('delete', f'external-factors/{factor.pk}/', None)]:
            self.assertEqual(self.call(c, method, path, body).status_code, 404, path)
        self.assertTrue(StudentCourse.objects.filter(pk=theirs.pk).exists())
        self.assertEqual(ExternalFactor.objects.get(pk=factor.pk).impact_level, 1)

    def test_only_students_and_only_own_data(self):
        for name in ['mulu.t', 'abel.k', 'rahel.m']:
            self.assertEqual(self.login(name).get(ME + 'academic-data/').status_code, 403)
        self.assertEqual(Client().get(ME + 'academic-data/').status_code, 401)
        data = self.login('yonas.g').get(ME + 'academic-data/').json()
        self.assertEqual([c['course_code'] for c in data['courses']], ['SAMPLE-IT01'])
        self.assertEqual(data['external_factors'], [])


class CourseTests(EntryBase):
    def test_add_from_curriculum_and_lifecycle(self):
        c = self.login('selam.b')
        o = self.new_offering()
        res = self.call(c, 'post', 'courses/', {'course_offering': str(o.pk), 'course_status': 'planned'})
        self.assertEqual(res.status_code, 201, res.content)
        sc = res.json()
        self.assertEqual((sc['attempt_number'], sc['source']), (1, 'student_reported'))
        self.assertEqual(self.call(c, 'patch', f"courses/{sc['id']}/", {'course_status': 'completed', 'final_grade': 'A', 'grade_point': '4'}).status_code, 400)
        self.assertEqual(self.call(c, 'patch', f"courses/{sc['id']}/", {'course_status': 'in_progress'}).status_code, 200)
        self.assertEqual(self.call(c, 'patch', f"courses/{sc['id']}/", {'course_status': 'completed'}).status_code, 400)  # no grade
        done = self.call(c, 'patch', f"courses/{sc['id']}/", {'course_status': 'completed', 'final_grade': 'B+', 'grade_point': '3.5'})
        self.assertEqual(done.status_code, 200, done.content)
        self.assertEqual(self.call(c, 'patch', f"courses/{sc['id']}/", {'course_status': 'in_progress'}).status_code, 400)  # completed is final
        self.assertEqual(self.call(c, 'patch', f"courses/{sc['id']}/", {'grade_point': '3.0'}).status_code, 200)  # but a grade can be corrected
        self.assertEqual(self.call(c, 'delete', f"courses/{sc['id']}/").status_code, 204)
        self.assertTrue(AuditLog.objects.filter(action='student_course_added').exists())

    def test_study_hours_attendance_and_attempt_correction(self):
        c = self.login('selam.b')
        res = self.call(c, 'post', 'courses/', {'course_offering': str(self.new_offering('SAMPLE-N5').pk), 'course_status': 'in_progress',
                                                'study_hours_range': '3-5', 'attendance_range': '75-89'}).json()
        self.assertEqual((res['study_hours_range'], res['attendance_range'], res['attempt_number']), ('3-5', '75-89', 1))
        got = self.call(c, 'patch', f"courses/{res['id']}/", {'study_hours_range': 'over-10', 'attendance_range': '90-up', 'attempt_number': 2})
        self.assertEqual((got.json()['study_hours_range'], got.json()['attendance_range'], got.json()['attempt_number']), ('over-10', '90-up', 2))
        for bad in ({'study_hours_range': '4-6'}, {'attendance_range': '100'}, {'attempt_number': 0}, {'attempt_number': 'x'}):
            self.assertEqual(self.call(c, 'patch', f"courses/{res['id']}/", bad).status_code, 400, bad)
        self.assertEqual(self.call(c, 'patch', f"courses/{res['id']}/", {'study_hours_range': ''}).json()['study_hours_range'], '')

    def test_rejections(self):
        c = self.login('selam.b')
        outside = self.new_offering('SAMPLE-N2', in_curriculum=False)
        mine = self.new_offering('SAMPLE-N3')
        draft = AcademicPeriod.objects.create(academic_year='2030/31', semester=1, start_date=datetime.date(2030, 9, 1),
                                              end_date=datetime.date(2031, 1, 1), status='draft')
        in_draft = self.new_offering('SAMPLE-N4', period=draft)
        for offering in (outside, in_draft):
            self.assertEqual(self.call(c, 'post', 'courses/', {'course_offering': str(offering.pk), 'course_status': 'planned'}).status_code, 400)
        self.assertEqual(self.call(c, 'post', 'courses/', {'course_offering': str(mine.pk), 'course_status': 'dropped'}).status_code, 400)
        self.assertEqual(self.call(c, 'post', 'courses/', {'course_offering': str(mine.pk), 'course_status': 'planned', 'final_grade': 'A',
                                                            'grade_point': '4'}).status_code, 400)
        self.assertEqual(self.call(c, 'post', 'courses/', {'course_offering': str(mine.pk), 'course_status': 'completed', 'final_grade': 'A',
                                                            'grade_point': '4.5'}).status_code, 400)
        self.assertEqual(self.call(c, 'post', 'courses/', {'course_offering': str(mine.pk), 'course_status': 'planned'}).status_code, 201)
        self.assertEqual(self.call(c, 'post', 'courses/', {'course_offering': str(mine.pk), 'course_status': 'planned'}).status_code, 400)  # duplicate
        existing = StudentCourse.objects.filter(student=self.selam, course_status='in_progress').first().course_offering
        self.assertEqual(self.call(c, 'post', 'courses/', {'course_offering': str(existing.pk), 'course_status': 'planned'}).status_code, 400)

    def test_cannot_add_course_without_a_programme(self):
        make_user('newcomer', role='student')
        Student.objects.create(user=make_user('fresh', role='student'), student_number='NEW/001', admission_year=2026, study_stage='first_year',
                               visibility_accepted_at='2026-01-01T00:00:00Z')
        c = self.login('fresh')
        o = self.new_offering('SAMPLE-N5')
        self.assertEqual(self.call(c, 'post', 'courses/', {'course_offering': str(o.pk), 'course_status': 'planned'}).status_code, 400)
        options = c.get(ME + 'academic-data/').json()['programme_options']
        self.assertTrue(options)
        self.assertEqual(self.call(c, 'put', 'programme/', {'programme_id': options[0]['programme_id']}).status_code, 200)
        self.assertEqual(self.call(c, 'put', 'programme/', {'programme_id': 'x'}).status_code, 400)


class MarkAndResultTests(EntryBase):
    def current(self):
        return StudentCourse.objects.filter(student=self.selam, course_status='in_progress').first()

    def test_mark_validation(self):
        c = self.login('selam.b')
        sc = StudentCourse.objects.filter(student=self.selam, course_status='in_progress', course_offering__course__course_code='SAMPLE-405').get()
        url = f'courses/{sc.pk}/marks/'
        self.assertEqual(self.call(c, 'post', url, {'assessment_type': 'test', 'weight': 20, 'mark': 25}).status_code, 400)  # mark over weight
        self.assertEqual(self.call(c, 'post', url, {'assessment_type': 'quiz', 'weight': 20}).status_code, 400)
        self.assertEqual(self.call(c, 'post', url, {'assessment_type': 'test', 'weight': 0}).status_code, 400)
        self.assertEqual(self.call(c, 'post', url, {'assessment_type': 'test', 'weight': 20, 'mark': -1}).status_code, 400)
        ok = self.call(c, 'post', url, {'assessment_type': 'test', 'weight': 60, 'mark': 40, 'due_at': '2026-11-01T09:00:00Z'})
        self.assertEqual(ok.status_code, 201, ok.content)
        self.assertEqual(self.call(c, 'post', url, {'assessment_type': 'test', 'weight': 60, 'mark': 40, 'due_at': '2026-11-01T09:00:00Z'}).status_code, 400)
        self.assertEqual(self.call(c, 'post', url, {'assessment_type': 'final', 'weight': 50}).status_code, 400)  # total above 100
        self.assertEqual(self.call(c, 'patch', f"marks/{ok.json()['id']}/", {'mark': 45}).status_code, 200)
        self.assertEqual(self.call(c, 'delete', f"marks/{ok.json()['id']}/").status_code, 204)

    def test_semester_results(self):
        c = self.login('selam.b')
        fresh = AcademicPeriod.objects.create(academic_year='2027/28', semester=1, start_date=datetime.date(2027, 9, 1),
                                              end_date=datetime.date(2028, 1, 1), status='published')
        good = {'academic_period': str(fresh.pk), 'semester_gpa': '3.2', 'credits_taken': 18}
        for bad in [{'semester_gpa': '4.5'}, {'semester_gpa': '-1'}, {'credits_taken': -3}, {'credits_taken': 99}, {'cgpa': '5'}]:
            self.assertEqual(self.call(c, 'post', 'semester-results/', {**good, **bad}).status_code, 400, bad)
        res = self.call(c, 'post', 'semester-results/', good)
        self.assertEqual(res.status_code, 201, res.content)
        self.assertEqual(self.call(c, 'post', 'semester-results/', good).status_code, 400)  # one per semester
        self.assertEqual(self.call(c, 'patch', f"semester-results/{res.json()['id']}/", {'cgpa': '3.3'}).json()['cgpa'], 3.3)
        self.assertEqual(self.call(c, 'delete', f"semester-results/{res.json()['id']}/").status_code, 204)


class ExternalFactorTests(EntryBase):
    def test_only_categories_level_and_sharing_can_be_stored(self):
        c = self.login('yonas.g')
        p = str(self.period().pk)
        ok = self.call(c, 'post', 'external-factors/', {'academic_period': p, 'categories': ['illness', 'internet_power'], 'impact_level': 2})
        self.assertEqual(ok.status_code, 201, ok.content)
        self.assertFalse(ok.json()['share_with_lecturer'])  # private by default
        self.assertEqual(set(ok.json()), {'id', 'period', 'categories', 'impact_level', 'share_with_lecturer'})
        self.assertEqual(ok.json()['categories'], ['illness', 'internet_power'])
        for bad in [{'note': 'I was in hospital'}, {'categories': ['travel']}, {'impact_level': 4}, {'impact_level': -1}, {'description': 'x'}]:
            self.assertEqual(self.call(c, 'post', 'external-factors/', {'academic_period': p, 'categories': ['family'], 'impact_level': 1, **bad}).status_code, 400, bad)
        self.assertEqual(self.call(c, 'post', 'external-factors/', {'academic_period': p, 'categories': ['work'], 'impact_level': 1}).status_code, 400)  # one statement a semester
        shared = self.call(c, 'patch', f"external-factors/{ok.json()['id']}/", {'share_with_lecturer': True, 'impact_level': 3, 'categories': ['work']})
        self.assertEqual((shared.json()['share_with_lecturer'], shared.json()['impact_level'], shared.json()['categories']), (True, 3, ['work']))

    def test_level_zero_means_none(self):
        c = self.login('yonas.g')
        ok = self.call(c, 'post', 'external-factors/', {'academic_period': str(self.period().pk), 'categories': [], 'impact_level': 0})
        self.assertEqual(ok.status_code, 201, ok.content)

    def test_audit_log_never_holds_factor_values(self):
        c = self.login('yonas.g')
        self.call(c, 'post', 'external-factors/', {'academic_period': str(self.period().pk), 'categories': ['financial'], 'impact_level': 3})
        entries = AuditLog.objects.filter(action='external_factor_added')
        self.assertEqual(entries.count(), 1)
        self.assertNotIn('financial', str(list(entries.values())))


class ProgressTests(EntryBase):
    def get(self, page, name='selam.b'):
        res = self.login(name).get(ME + page)
        self.assertEqual(res.status_code, 200, res.content)
        return res

    def test_progress_classification_and_totals(self):
        p = self.get('progress/').json()
        s = {c['course_code']: c for c in p['courses']}
        self.assertEqual((s['SAMPLE-HR']['status'], s['SAMPLE-HR']['repeated'], s['SAMPLE-401']['status'], s['SAMPLE-O1']['status']),
                         ('completed', True, 'in_progress', 'outstanding'))
        self.assertEqual((p['totals']['completed']['credits'], p['totals']['in_progress']['credits'], p['totals']['outstanding']['credits']), (106, 17, 19))
        self.assertEqual(p['required_credits'], 142)
        self.assertEqual(len(p['gpa_trend']), 6)
        self.assertEqual(p['source'], 'student_reported')

    def test_failed_and_unconfigured_pass_rule(self):
        StudentCourse.objects.filter(attempt_number=2, course_offering__course__course_code='SAMPLE-HR').update(grade_point='0.00', final_grade='F')
        self.assertEqual({c['course_code']: c['status'] for c in self.get('progress/').json()['courses']}['SAMPLE-HR'], 'failed')
        from django.conf import settings
        with override_settings(ACADEMIC_RULES={**settings.ACADEMIC_RULES, 'minimum_pass_grade_points': None}):
            p = self.get('progress/').json()
        self.assertFalse(p['pass_rule_configured'])
        self.assertNotIn('failed', p['totals'])
        self.assertNotIn('completed', p['totals'])

    def test_progress_never_contains_estimates(self):
        text = str(self.get('progress/').json()) + self.get('progress/download/').content.decode()
        self.assertTrue(PredictionResult.objects.exists())
        for word in ('sample-0.1', 'at_risk', 'risk_probability', 'predicted_gpa', 'early_warning'):
            self.assertNotIn(word, text)

    def test_download_is_own_csv_and_safe(self):
        Course.objects.filter(course_code='SAMPLE-401').update(title='=HYPERLINK("x")')
        res = self.get('progress/download/')
        self.assertTrue(res['Content-Type'].startswith('text/csv'))
        body = res.content.decode()
        self.assertIn('Student-reported', body)
        self.assertIn("'=HYPERLINK", body)
        self.assertNotIn('selam.b@example.test', body)
        self.assertNotIn('SAMPLE-IT01', body)
        self.assertEqual(Client().get(ME + 'progress/download/').status_code, 401)

    def test_no_programme_is_reported_not_guessed(self):
        Student.objects.filter(pk=self.selam.pk).update(curriculum_version=None)
        p = self.get('progress/').json()
        self.assertIsNone(p['required_credits'])
        self.assertEqual(p['courses'], [])

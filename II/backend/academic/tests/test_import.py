from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import AcademicPeriod, Course, CourseOffering, CourseResult, Registration, SemesterSummary, Student
from accounts.models import AuditLog
from accounts.tests.helpers import PASSWORD

URL = '/api/v1/admin/imports/'


@override_settings(DEBUG=True)
class ImportTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)
        cls.period = AcademicPeriod.objects.get(status='open')
        cls.student = Student.objects.get(student_number='SAMPLE-0002')
        course = Course.objects.create(course_code='IMP-1', course_title='Import sample', credit_hours=3, status='active')
        CourseOffering.objects.create(course=course, academic_period=cls.period, section='A')
        cls.year, cls.sem = cls.period.academic_year, cls.period.semester

    def login(self, username='dawit.a'):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': username, 'password': PASSWORD}, content_type='application/json',
               HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def post(self, kind, text, commit=True, name='file.csv', client=None):
        c = client or self.login()
        return c.post(URL, {'kind': kind, 'content': text, 'file_name': name, 'commit': commit},
                      content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def reg_csv(self, *rows):
        return 'student_number,course_code,academic_year,semester,section\n' + ''.join(
            f'{n},{c},{self.year},{self.sem},A\n' for n, c in rows)

    def test_only_admin(self):
        for u in ['selam.b', 'mulu.t', 'hana.g', 'abel.k', 'rahel.m']:
            c = self.login(u)
            self.assertEqual(c.get(URL).status_code, 403)
            self.assertEqual(self.post('registrations', 'x', client=c).status_code, 403)
        self.assertEqual(Client().post(URL, {}).status_code, 401)

    def test_csrf_needed(self):
        c = self.login()
        self.assertEqual(c.post(URL, {'kind': 'registrations', 'content': 'x', 'file_name': 'a.csv'}, content_type='application/json').status_code, 403)

    def test_check_only_saves_nothing_and_writes_no_audit(self):
        before = Registration.objects.count()
        res = self.post('registrations', self.reg_csv(('SAMPLE-0002', 'IMP-1')), commit=False).json()
        self.assertEqual((res['accepted'], res['rejected_count'], res['saved']), (1, 0, False))
        self.assertEqual(Registration.objects.count(), before)
        self.assertFalse(AuditLog.objects.filter(action='data_import').exists())

    def test_registrations_import_reports_rejected_rows(self):
        text = self.reg_csv(('SAMPLE-0002', 'IMP-1'), ('NOPE', 'IMP-1'), ('SAMPLE-0002', 'NOCOURSE'), ('SAMPLE-0002', 'IMP-1'))
        res = self.post('registrations', text).json()
        self.assertEqual((res['accepted'], res['rejected_count']), (1, 3))
        self.assertEqual([r['line'] for r in res['rejected']], [3, 4, 5])
        self.assertIn('already exists', res['rejected'][2]['reason'])  # duplicate inside the file
        reg = Registration.objects.get(student=self.student, offering__course__course_code='IMP-1')
        self.assertEqual((reg.attempt_number, reg.registration_status), (1, 'registered'))
        again = self.post('registrations', self.reg_csv(('SAMPLE-0002', 'IMP-1'))).json()
        self.assertEqual((again['accepted'], again['saved']), (0, False))  # never overwrites existing records
        entry = AuditLog.objects.filter(action='data_import').order_by('occurred_at').first()
        self.assertEqual(entry.context_summary, {'file_name': 'file.csv', 'kind': 'registrations', 'accepted': 1, 'rejected': 3})

    def test_results_need_registration_and_never_replace(self):
        head = 'student_number,course_code,academic_year,semester,section,total_score,letter_grade,grade_points\n'
        row = f'SAMPLE-0002,IMP-1,{self.year},{self.sem},A,78.5,B+,3.30\n'
        res = self.post('results', head + row).json()
        self.assertEqual((res['accepted'], res['rejected_count']), (0, 1))
        self.assertIn('Import registrations first', res['rejected'][0]['reason'])
        self.post('registrations', self.reg_csv(('SAMPLE-0002', 'IMP-1')))
        self.assertEqual(self.post('results', head + row).json()['accepted'], 1)
        result = CourseResult.objects.get(registration__student=self.student, registration__offering__course__course_code='IMP-1')
        self.assertEqual((str(result.grade_points), result.letter_grade, result.result_status, result.finalized_by), ('3.30', 'B+', 'final', None))
        self.assertEqual(result.registration.registration_status, 'completed')
        again = self.post('results', head + row.replace('78.5', '10')).json()
        self.assertIn('already exists', again['rejected'][0]['reason'])
        result.refresh_from_db()
        self.assertEqual(str(result.total_score), '78.50')

    def test_bad_values_are_rejected_per_row(self):
        self.post('registrations', self.reg_csv(('SAMPLE-0002', 'IMP-1')))
        head = 'student_number,course_code,academic_year,semester,total_score,grade_points,result_status\n'
        for bad in [f'SAMPLE-0002,IMP-1,{self.year},{self.sem},abc,,final', f'SAMPLE-0002,IMP-1,{self.year},{self.sem},-1,,final',
                    f'SAMPLE-0002,IMP-1,{self.year},{self.sem},,12,final', f'SAMPLE-0002,IMP-1,{self.year},{self.sem},50,,odd',
                    f'SAMPLE-0002,IMP-1,{self.year},{self.sem},,,final', f'SAMPLE-0002,IMP-1,1999/00,{self.sem},50,,final']:
            res = self.post('results', head + bad + '\n').json()
            self.assertEqual((res['accepted'], res['rejected_count']), (0, 1), bad)
        self.assertFalse(CourseResult.objects.filter(registration__offering__course__course_code='IMP-1').exists())

    def test_summaries_import(self):
        free = AcademicPeriod.objects.exclude(summaries__student=self.student).exclude(pk=self.period.pk).first()
        text = ('student_number,academic_year,semester,semester_credits,semester_gpa,cumulative_gpa\n'
                f'SAMPLE-0002,{free.academic_year},{free.semester},17,3.10,3.05\n'
                f'SAMPLE-0002,{self.year},{self.sem},-3,,\n')
        res = self.post('summaries', text).json()
        self.assertEqual((res['accepted'], res['rejected_count']), (1, 1))
        s = SemesterSummary.objects.get(student=self.student, academic_period=free)
        self.assertEqual((str(s.semester_credits), s.source), ('17.0', 'official'))
        self.assertEqual(self.post('summaries', text).json()['accepted'], 0)  # already exists

    def test_unusable_files_are_refused_whole(self):
        for kind, text, name in [('registrations', '', 'a.csv'), ('registrations', 'student_number\nx\n', 'a.csv'),
                                 ('registrations', self.reg_csv(), 'a.csv'),
                                 ('registrations', 'student_number,course_code,academic_year,semester,extra\n1,2,3,4,5\n', 'a.csv'),
                                 ('nonsense', 'x', 'a.csv'), ('registrations', self.reg_csv(('SAMPLE-0002', 'IMP-1')), 'a.xlsx')]:
            res = self.post(kind, text, name=name)
            self.assertEqual(res.status_code, 400, (kind, name))
            self.assertIn('detail', res.json())
        self.assertFalse(AuditLog.objects.filter(action='data_import').exists())

    def test_interrupted_import_saves_nothing(self):
        from unittest import mock
        calls = []
        real = Registration.objects.create

        def flaky(**kw):
            calls.append(1)
            if len(calls) == 2:
                raise RuntimeError('boom')
            return real(**kw)
        other = Course.objects.create(course_code='IMP-2', course_title='Two', credit_hours=3, status='active')
        CourseOffering.objects.create(course=other, academic_period=self.period, section='A')
        before = Registration.objects.count()
        c = self.login()
        c.raise_request_exception = False
        with mock.patch.object(Registration.objects, 'create', side_effect=flaky):
            res = self.post('registrations', self.reg_csv(('SAMPLE-0002', 'IMP-1'), ('SAMPLE-0002', 'IMP-2')), client=c)
        self.assertEqual(res.status_code, 500)
        self.assertEqual(Registration.objects.count(), before)

    def test_overview_shows_last_import(self):
        c = self.login()
        self.assertIsNone(c.get('/api/v1/admin/accounts/overview/').json()['last_import'])
        self.post('registrations', self.reg_csv(('SAMPLE-0002', 'IMP-1')), name='sem1.csv', client=c)
        last = c.get('/api/v1/admin/accounts/overview/').json()['last_import']
        self.assertEqual((last['file_name'], last['accepted'], last['rejected']), ('sem1.csv', 1, 0))

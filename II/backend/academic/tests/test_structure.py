from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from academic.models import (AcademicPeriod, Course, CourseOffering, CurriculumVersion, Department, Prerequisite, Programme,
                             Staff, Student)
from accounts.models import AuditLog
from accounts.tests.helpers import PASSWORD

BASE = '/api/v1/admin/structure/'
RESOURCES = ['departments', 'programmes', 'courses', 'periods', 'curricula', 'curriculum-courses', 'prerequisites', 'offerings']


@override_settings(DEBUG=True)
class StructureTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_test_accounts', '--password', PASSWORD, verbosity=0)

    def login(self, username):
        c = Client(enforce_csrf_checks=True)
        c.get('/api/v1/auth/csrf/')
        c.post('/api/v1/auth/login/', {'username': username, 'password': PASSWORD}, content_type='application/json',
               HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)
        return c

    def setUp(self):
        self.admin = self.login('dawit.a')

    def call(self, method, path, data=None, client=None):
        c = client or self.admin
        return getattr(c, method)(BASE + path, data, content_type='application/json', HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value)

    def ok(self, res, status=200):
        self.assertEqual(res.status_code, status, res.content)
        return res.json() if res.content else None

    # --- access ---
    def test_only_admin_may_use_structure_endpoints(self):
        for username in ['selam.b', 'mulu.t', 'hana.g', 'abel.k', 'rahel.m']:
            c = self.login(username)
            for r in RESOURCES:
                self.assertEqual(self.call('get', f'{r}/', client=c).status_code, 403, (username, r))
                self.assertEqual(self.call('post', f'{r}/', {}, client=c).status_code, 403, (username, r))
        for r in RESOURCES:
            self.assertEqual(Client().get(BASE + r + '/').status_code, 401)
        c = self.login('selam.b')
        course = Course.objects.first()
        self.assertEqual(self.call('patch', f'courses/{course.pk}/', {'course_title': 'x'}, client=c).status_code, 403)
        self.assertEqual(self.call('delete', f'courses/{course.pk}/', client=c).status_code, 403)

    def test_csrf_required_for_writes(self):
        res = self.admin.post(BASE + 'departments/', {'department_code': 'XX', 'department_name': 'X'}, content_type='application/json')
        self.assertEqual(res.status_code, 403)

    # --- departments / programmes ---
    def test_department_and_programme_crud_with_audit(self):
        d = self.ok(self.call('post', 'departments/', {'department_code': 'ee', 'department_name': 'Sample dept'}), 201)
        self.assertEqual(d['department_code'], 'EE')
        self.assertEqual(self.call('post', 'departments/', {'department_code': 'EE', 'department_name': 'Again'}).status_code, 400)
        p = self.ok(self.call('post', 'programmes/', {'department': d['department_id'], 'programme_code': 'P1', 'programme_name': 'Prog'}), 201)
        self.assertEqual(p['department_code'], 'EE')
        self.assertEqual(self.call('post', 'programmes/', {'department': d['department_id'], 'programme_code': 'P1', 'programme_name': 'Dup'}).status_code, 400)
        self.ok(self.call('patch', f"programmes/{p['programme_id']}/", {'programme_name': 'Renamed'}))
        self.ok(self.call('delete', f"programmes/{p['programme_id']}/"), 204)
        actions = list(AuditLog.objects.filter(action__startswith='structure_').order_by('occurred_at').values_list('action', flat=True))
        self.assertEqual(actions, ['structure_department_created', 'structure_programme_created',
                                   'structure_programme_updated', 'structure_programme_deleted'])

    def test_records_with_history_cannot_be_deleted(self):
        cs = Department.objects.get(department_code='CS')
        res = self.call('delete', f'departments/{cs.pk}/')
        self.assertEqual(res.status_code, 400)
        self.assertIn('cannot be deleted', res.json()['detail'])
        self.assertTrue(Department.objects.filter(pk=cs.pk).exists())
        used_course = Course.objects.get(course_code='SAMPLE-401')
        self.assertEqual(self.call('delete', f'courses/{used_course.pk}/').status_code, 400)
        offering = CourseOffering.objects.filter(registrations__isnull=False).first()
        self.assertEqual(self.call('delete', f'offerings/{offering.pk}/').status_code, 400)
        period = AcademicPeriod.objects.first()
        self.assertEqual(self.call('delete', f'periods/{period.pk}/').status_code, 400)

    # --- courses ---
    def test_course_rules(self):
        c = self.ok(self.call('post', 'courses/', {'course_code': 'NEW-1', 'course_title': 'New', 'credit_hours': '3'}), 201)
        self.assertEqual(c['status'], 'active')
        for bad in [{'course_code': 'new-1'}, {'credit_hours': '0'}, {'credit_hours': '-2'}, {'status': 'gone'}]:
            data = {'course_code': 'NEW-2', 'course_title': 'x', 'credit_hours': '3', **bad}
            self.assertEqual(self.call('post', 'courses/', data).status_code, 400, bad)
        self.assertEqual(self.call('post', 'courses/', {}).status_code, 400)
        self.ok(self.call('patch', f"courses/{c['course_id']}/", {'credit_hours': '4'}))  # no registrations yet
        used = Course.objects.get(course_code='SAMPLE-401')
        res = self.call('patch', f'courses/{used.pk}/', {'credit_hours': '9'})
        self.assertEqual(res.status_code, 400)
        used.refresh_from_db()
        self.assertEqual(float(used.credit_hours), 4.0)
        self.ok(self.call('patch', f'courses/{used.pk}/', {'course_title': 'Compiler Design II'}))  # title may change

    # --- periods ---
    def test_period_rules(self):
        data = {'academic_year': '2027/28', 'semester': 'Semester I', 'start_date': '2027-09-01', 'end_date': '2028-01-20', 'status': 'planned'}
        p = self.ok(self.call('post', 'periods/', data), 201)
        self.assertEqual(self.call('post', 'periods/', data).status_code, 400)  # duplicate
        self.assertEqual(self.call('post', 'periods/', {**data, 'semester': 'II', 'end_date': '2027-08-01'}).status_code, 400)
        self.assertEqual(self.call('patch', f"periods/{p['academic_period_id']}/", {'status': 'open'}).status_code, 400)  # one is open
        closed = AcademicPeriod.objects.filter(status='closed').first()
        self.assertEqual(self.call('patch', f'periods/{closed.pk}/', {'status': 'open'}).status_code, 400)  # no reopening
        current = AcademicPeriod.objects.get(status='open')
        self.ok(self.call('patch', f'periods/{current.pk}/', {'status': 'closed'}))
        self.ok(self.call('patch', f"periods/{p['academic_period_id']}/", {'status': 'open'}))

    # --- curricula ---
    def test_curriculum_versions_and_locking(self):
        prog = Programme.objects.get(programme_code='SAMPLE-CS')
        v = self.ok(self.call('post', 'curricula/', {'programme': str(prog.pk), 'version_name': 'Draft 2', 'effective_from': '2027-09-01'}), 201)
        self.assertEqual((v['course_count'], v['student_count']), (0, 0))
        self.assertEqual(self.call('post', 'curricula/', {'programme': str(prog.pk), 'version_name': 'Draft 2', 'effective_from': '2027-09-01'}).status_code, 400)
        course = Course.objects.get(course_code='SAMPLE-401')
        row = self.ok(self.call('post', 'curriculum-courses/', {'curriculum_version': v['curriculum_version_id'], 'course': str(course.pk),
                                                                'requirement_type': 'core', 'recommended_year': 4}), 201)
        self.assertEqual(row['course_code'], 'SAMPLE-401')
        self.assertEqual(self.call('post', 'curriculum-courses/', {'curriculum_version': v['curriculum_version_id'], 'course': str(course.pk),
                                                                   'requirement_type': 'core'}).status_code, 400)  # duplicate
        self.ok(self.call('patch', f"curriculum-courses/{row['curriculum_course_id']}/", {'recommended_year': 3}))
        self.ok(self.call('delete', f"curriculum-courses/{row['curriculum_course_id']}/"), 204)
        used = CurriculumVersion.objects.get(version_name='Sample curriculum')
        listed = {x['version_name']: x for x in self.ok(self.call('get', f'curricula/?programme={prog.pk}'))}
        self.assertGreater(listed['Sample curriculum']['student_count'], 0)
        self.assertEqual(listed['Draft 2']['student_count'], 0)
        res = self.call('post', 'curriculum-courses/', {'curriculum_version': str(used.pk), 'course': str(course.pk), 'requirement_type': 'core'})
        self.assertEqual(res.status_code, 400)
        self.assertIn('assigned to students', res.json()['detail'])
        row_in_use = used.courses.first()
        self.assertEqual(self.call('delete', f'curriculum-courses/{row_in_use.pk}/').status_code, 400)
        self.assertEqual(self.call('patch', f'curriculum-courses/{row_in_use.pk}/', {'recommended_year': 2}).status_code, 400)
        self.assertEqual(self.call('delete', f'curricula/{used.pk}/').status_code, 400)
        self.ok(self.call('patch', f'curricula/{used.pk}/', {'effective_to': '2030-01-01'}))  # setting an end date is allowed

    def test_inactive_course_cannot_join_curriculum_or_be_offered(self):
        inactive = Course.objects.create(course_code='OLD-1', course_title='Old', credit_hours=3, status='inactive')
        version = self.ok(self.call('post', 'curricula/', {'programme': str(Programme.objects.first().pk), 'version_name': 'V9', 'effective_from': '2027-01-01'}), 201)
        res = self.call('post', 'curriculum-courses/', {'curriculum_version': version['curriculum_version_id'], 'course': str(inactive.pk), 'requirement_type': 'core'})
        self.assertEqual(res.status_code, 400)
        res = self.call('post', 'offerings/', {'course': str(inactive.pk), 'academic_period': str(AcademicPeriod.objects.get(status='open').pk), 'section': 'A'})
        self.assertEqual(res.status_code, 400)

    # --- prerequisites ---
    def test_prerequisites_verify_and_reject_cycles(self):
        a, b, c = (Course.objects.create(course_code=f'PQ-{i}', course_title=i, credit_hours=3, status='active') for i in 'ABC')
        make = lambda x, y: self.call('post', 'prerequisites/', {'course': str(x.pk), 'prerequisite_course': str(y.pk), 'prerequisite_type': 'required'})
        p = self.ok(make(b, a), 201)
        self.assertFalse(p['is_verified'])  # starts unverified
        self.assertEqual(make(b, a).status_code, 400)  # duplicate
        self.assertEqual(make(a, a).status_code, 400)  # itself
        self.ok(make(c, b), 201)
        self.assertEqual(make(a, c).status_code, 400)  # a <- c <- b <- a would be a cycle
        self.assertTrue(self.ok(self.call('patch', f"prerequisites/{p['prerequisite_id']}/", {'is_verified': True}))['is_verified'])
        self.assertIn('is_verified', AuditLog.objects.get(action='structure_prerequisite_updated').context_summary['fields'])
        self.ok(self.call('delete', f"prerequisites/{p['prerequisite_id']}/"), 204)
        self.assertFalse(Prerequisite.objects.filter(pk=p['prerequisite_id']).exists())

    def test_unverified_prerequisite_stays_hidden_from_students(self):
        a, b = (Course.objects.create(course_code=f'PV-{i}', course_title=i, credit_hours=3, status='active') for i in 'AB')
        self.ok(self.call('post', 'prerequisites/', {'course': str(b.pk), 'prerequisite_course': str(a.pk), 'prerequisite_type': 'required'}), 201)
        self.assertFalse(Prerequisite.objects.get(course=b).is_verified)

    # --- offerings ---
    def test_offering_rules(self):
        period = AcademicPeriod.objects.get(status='open')
        course = Course.objects.create(course_code='OFF-1', course_title='Off', credit_hours=3, status='active')
        lecturer = Staff.objects.get(user__username='mulu.t')
        data = {'course': str(course.pk), 'academic_period': str(period.pk), 'section': 'A', 'instructor_staff': str(lecturer.pk)}
        o = self.ok(self.call('post', 'offerings/', data), 201)
        self.assertEqual((o['instructor_name'], o['period_label']), ('Mulu Tadesse', '2026/27 Semester I'))
        self.assertEqual(self.call('post', 'offerings/', data).status_code, 400)  # same section twice
        advisor = Staff.objects.get(user__username='hana.g')
        self.assertEqual(self.call('post', 'offerings/', {**data, 'section': 'B', 'instructor_staff': str(advisor.pk)}).status_code, 400)
        closed = AcademicPeriod.objects.filter(status='closed').first()
        self.assertEqual(self.call('post', 'offerings/', {**data, 'academic_period': str(closed.pk)}).status_code, 400)
        used = CourseOffering.objects.filter(registrations__isnull=False).first()
        self.assertEqual(self.call('patch', f'offerings/{used.pk}/', {'academic_period': str(period.pk), 'course': str(course.pk)}).status_code, 400)
        self.ok(self.call('delete', f"offerings/{o['offering_id']}/"), 204)

    def test_instructor_list_is_lecturers_only_and_admin_only(self):
        names = [x['full_name'] for x in self.ok(self.call('get', 'instructors/'))]
        self.assertEqual(names, ['Mulu Tadesse'])
        self.assertEqual(self.call('get', 'instructors/', client=self.login('selam.b')).status_code, 403)

    # --- accounts: curriculum assignment (FR-14) ---
    def test_admin_can_assign_curriculum_version_to_a_student(self):
        student = Student.objects.get(user__username='yonas.g')  # IT student: no curriculum yet
        it = Programme.objects.get(programme_code='SAMPLE-IT')
        v = self.ok(self.call('post', 'curricula/', {'programme': str(it.pk), 'version_name': 'IT v1', 'effective_from': '2023-09-01'}), 201)
        url = f'/api/v1/admin/accounts/{student.user_id}/'
        patch = lambda body: self.admin.patch(url, body, content_type='application/json', HTTP_X_CSRFTOKEN=self.admin.cookies['csrftoken'].value)
        wrong = CurriculumVersion.objects.get(version_name='Sample curriculum')  # belongs to the CS programme
        self.assertEqual(patch({'curriculum_version_id': str(wrong.pk)}).status_code, 400)
        res = patch({'curriculum_version_id': v['curriculum_version_id']})
        self.assertEqual((res.status_code, res.json()['curriculum_version_id']), (200, v['curriculum_version_id']))
        self.assertIn('curriculum_version', AuditLog.objects.filter(action='account_updated').latest('occurred_at').context_summary['fields'])
        student.refresh_from_db()
        self.assertIsNotNone(student.curriculum_version_id)
        self.assertEqual(patch({'curriculum_version_id': None}).status_code, 200)
        self.assertIn('IT v1', [x['name'] for x in self.admin.get('/api/v1/admin/accounts/overview/').json()['curriculum_versions']])

from django.core.cache import cache
from django.test import Client, TestCase

from academic.models import Department, Programme, Staff, Student
from accounts.models import AuditLog, Role, User
from .helpers import PASSWORD, make_user

BASE = '/api/v1/admin/accounts/'
OVERVIEW = BASE + 'overview/'
NEW_PASSWORD = 'Temp-Only-Passw0rd-91'  # fictional, tests only
ROLES = ['student', 'lecturer', 'advisor', 'head', 'admin', 'placement']


class AdminAccountTests(TestCase):
    def setUp(self):
        cache.clear()
        cs = Department.objects.create(department_code='CS', department_name='Computer Science')
        it = Department.objects.create(department_code='IT', department_name='Information Technology')
        Programme.objects.create(department=cs, programme_code='P-CS', programme_name='Sample CS')
        Programme.objects.create(department=it, programme_code='P-IT', programme_name='Sample IT')
        self.admin = make_user('boss', role='admin')
        Staff.objects.create(user=self.admin, staff_number='S-0', staff_type='System Administrator')
        self.client = Client(enforce_csrf_checks=True)
        self.login(self.client, 'boss')

    def login(self, client, username):
        client.get('/api/v1/auth/csrf/')
        res = client.post('/api/v1/auth/login/', {'username': username, 'password': PASSWORD},
                          content_type='application/json', HTTP_X_CSRFTOKEN=client.cookies['csrftoken'].value)
        self.assertEqual(res.status_code, 200)

    def send(self, method, url, data=None, client=None):
        client = client or self.client
        return getattr(client, method)(url, data, content_type='application/json',
                                       HTTP_X_CSRFTOKEN=client.cookies['csrftoken'].value)

    def student_data(self, **extra):
        return {'full_name': 'Test Student', 'username': 'stu1', 'email': 'stu1@example.test', 'role': 'student',
                'password': NEW_PASSWORD, 'programme_code': 'P-CS', 'student_number': 'T-1', 'admission_year': 2024, **extra}

    def staff_data(self, role='lecturer', **extra):
        return {'full_name': 'Test Staff', 'username': 'stf1', 'email': 'stf1@example.test', 'role': role,
                'password': NEW_PASSWORD, 'staff_number': 'T-S1', 'department_code': 'CS', **extra}

    # --- access control ---
    def test_only_admin_can_use_every_endpoint(self):
        target = make_user('victim', role='student')
        for role in ROLES:
            if role == 'admin':
                continue
            client = Client(enforce_csrf_checks=True)
            make_user(f'x_{role}', role=role)
            self.login(client, f'x_{role}')
            for method, url in [('get', OVERVIEW), ('post', BASE), ('patch', f'{BASE}{target.user_id}/')]:
                self.assertEqual(self.send(method, url, {}, client).status_code, 403, f'{role} {method}')
        anon = Client(enforce_csrf_checks=True)
        anon.get('/api/v1/auth/csrf/')
        for method, url in [('get', OVERVIEW), ('post', BASE), ('patch', f'{BASE}{target.user_id}/')]:
            self.assertEqual(self.send(method, url, {}, anon).status_code, 401)

    def test_csrf_required(self):
        res = self.client.post(BASE, self.student_data(), content_type='application/json')
        self.assertEqual(res.status_code, 403)

    # --- overview ---
    def test_overview_shape(self):
        make_user('stu', role='student')  # no profile: must not break the listing
        data = self.client.get(OVERVIEW).json()
        self.assertIsNone(data['last_import'])
        self.assertEqual([d['code'] for d in data['departments']], ['CS', 'IT'])
        self.assertEqual({p['code']: p['department_code'] for p in data['programmes']}, {'P-CS': 'CS', 'P-IT': 'IT'})
        boss = next(a for a in data['accounts'] if a['username'] == 'boss')
        self.assertEqual((boss['role'], boss['department']), ('admin', None))
        self.assertIsNotNone(boss['last_login'])
        self.assertNotIn('password', str(data))

    # --- create ---
    def test_create_student_and_log_in(self):
        res = self.send('post', BASE, self.student_data())
        self.assertEqual(res.status_code, 201, res.content)
        body = res.json()
        self.assertEqual((body['role'], body['department'], body['programme_code']), ('student', 'Computer Science', 'P-CS'))
        self.assertNotIn('password', body)
        user = User.objects.get(username='stu1')
        self.assertTrue(user.check_password(NEW_PASSWORD))
        self.assertEqual(user.student_profile.student_number, 'T-1')
        other = Client()
        res = other.post('/api/v1/auth/login/', {'username': 'stu1', 'password': NEW_PASSWORD}, content_type='application/json')
        self.assertEqual(res.status_code, 200)

    def test_create_each_staff_role(self):
        for i, role in enumerate(['lecturer', 'advisor', 'head', 'admin', 'placement']):
            data = self.staff_data(role, username=f'n{i}', email=f'n{i}@example.test', staff_number=f'N{i}')
            if role in ('admin', 'placement'):
                data['department_code'] = 'CS'  # ignored: university-wide
            res = self.send('post', BASE, data)
            self.assertEqual(res.status_code, 201, (role, res.content))
            self.assertEqual(res.json()['department_code'], 'CS' if role in ('lecturer', 'advisor', 'head') else None)

    def test_create_validation(self):
        make_user('taken', role='student')
        cases = [
            (self.student_data(username='taken'), 'username'),
            (self.student_data(email='TAKEN@example.test'), 'email'),
            (self.student_data(password='short'), 'password'),
            (self.student_data(password='password1234'), 'password'),
            (self.student_data(role='nope'), 'role'),
            (self.student_data(programme_code='ZZ'), 'programme_code'),
            (self.student_data(admission_year=2999), 'admission_year'),
            (self.staff_data(department_code=None), 'department_code'),
            (self.staff_data(department_code='ZZ'), 'department_code'),
            ({k: v for k, v in self.student_data().items() if k != 'student_number'}, 'student_number'),
            ({k: v for k, v in self.staff_data().items() if k != 'staff_number'}, 'staff_number'),
            ({}, 'full_name'),
        ]
        for data, field in cases:
            res = self.send('post', BASE, data)
            self.assertEqual(res.status_code, 400, data)
            self.assertIn('detail', res.json())
            if field:
                self.assertIn(field, res.json()['errors'], data)
        self.assertEqual(User.objects.count(), 2)  # boss and taken only: nothing half-created

    def test_duplicate_numbers(self):
        self.assertEqual(self.send('post', BASE, self.student_data()).status_code, 201)
        res = self.send('post', BASE, self.student_data(username='s2', email='s2@example.test'))
        self.assertIn('student_number', res.json()['errors'])
        self.assertEqual(self.send('post', BASE, self.staff_data()).status_code, 201)
        res = self.send('post', BASE, self.staff_data(username='s3', email='s3@example.test'))
        self.assertIn('staff_number', res.json()['errors'])

    def test_creation_is_atomic(self):
        from unittest import mock
        with mock.patch('accounts.services.Student.objects.create', side_effect=RuntimeError('boom')):
            client = Client(enforce_csrf_checks=True, raise_request_exception=False)
            self.login(client, 'boss')
            self.assertEqual(self.send('post', BASE, self.student_data(), client).status_code, 500)
        self.assertFalse(User.objects.filter(username='stu1').exists())

    # --- edit ---
    def make_student(self):
        self.send('post', BASE, self.student_data())
        return User.objects.get(username='stu1')

    def test_edit_fields_and_audit(self):
        user = self.make_student()
        res = self.send('patch', f'{BASE}{user.user_id}/', {
            'full_name': 'Renamed', 'programme_code': 'P-IT', 'student_number': 'T-9', 'username': 'stu1'})
        self.assertEqual(res.status_code, 200, res.content)
        self.assertEqual((res.json()['full_name'], res.json()['department_code']), ('Renamed', 'IT'))
        entry = AuditLog.objects.get(action='account_updated')
        self.assertEqual(set(entry.context_summary['fields']), {'full_name', 'programme', 'student_number'})

    def test_username_cannot_change(self):
        user = self.make_student()
        res = self.send('patch', f'{BASE}{user.user_id}/', {'username': 'newname'})
        self.assertEqual(res.status_code, 400)

    def test_status_change_blocks_login_and_is_audited(self):
        user = self.make_student()
        other = Client(enforce_csrf_checks=True)
        other.get('/api/v1/auth/csrf/')
        for status in ('suspended', 'deactivated'):
            res = self.send('patch', f'{BASE}{user.user_id}/', {'account_status': status})
            self.assertEqual(res.status_code, 200)
            res = self.send('post', '/api/v1/auth/login/', {'username': 'stu1', 'password': NEW_PASSWORD}, other)
            self.assertEqual(res.status_code, 403)
        self.assertEqual(self.send('patch', f'{BASE}{user.user_id}/', {'account_status': 'active'}).status_code, 200)
        self.assertEqual(AuditLog.objects.filter(action='account_status_changed').count(), 3)

    def test_locked_cannot_be_set_by_admin(self):
        user = self.make_student()
        self.assertEqual(self.send('patch', f'{BASE}{user.user_id}/', {'account_status': 'locked'}).status_code, 400)

    def test_role_change_within_staff_only(self):
        self.send('post', BASE, self.staff_data())
        user = User.objects.get(username='stf1')
        res = self.send('patch', f'{BASE}{user.user_id}/', {'role': 'advisor'})
        self.assertEqual((res.status_code, res.json()['role']), (200, 'advisor'))
        self.assertEqual(Staff.objects.get(user=user).staff_type, 'Academic Advisor')
        self.assertEqual(AuditLog.objects.get(action='account_role_changed').context_summary, {'from': 'lecturer', 'to': 'advisor'})
        self.assertEqual(self.send('patch', f'{BASE}{user.user_id}/', {'role': 'student'}).status_code, 400)
        res = self.send('patch', f'{BASE}{user.user_id}/', {'role': 'admin'})
        self.assertEqual((res.status_code, res.json()['department_code']), (200, None))
        student = self.make_student()
        self.assertEqual(self.send('patch', f'{BASE}{student.user_id}/', {'role': 'lecturer'}).status_code, 400)

    def test_cannot_demote_or_suspend_self(self):
        for body in ({'account_status': 'suspended'}, {'account_status': 'deactivated'}):
            self.assertEqual(self.send('patch', f'{BASE}{self.admin.user_id}/', body).status_code, 400)
        self.assertEqual(self.send('patch', f'{BASE}{self.admin.user_id}/', {'role': 'lecturer'}).status_code, 400)
        self.assertEqual(self.send('patch', f'{BASE}{self.admin.user_id}/', {'full_name': 'Boss Renamed'}).status_code, 200)

    def test_another_admin_can_be_suspended_while_one_remains(self):
        second = make_user('boss2', role='admin')
        Staff.objects.create(user=second, staff_number='S-2', staff_type='System Administrator')
        self.assertEqual(self.send('patch', f'{BASE}{second.user_id}/', {'account_status': 'suspended'}).status_code, 200)
        self.assertEqual(self.send('patch', f'{BASE}{second.user_id}/', {'account_status': 'active'}).status_code, 200)

    def test_unknown_account_404(self):
        self.assertEqual(self.send('patch', f'{BASE}00000000-0000-0000-0000-000000000000/', {}).status_code, 404)

    def test_audit_in_overview_has_no_secrets(self):
        self.send('post', BASE, self.student_data())
        data = self.client.get(OVERVIEW).json()
        self.assertEqual(data['audit'][0]['action'], 'Created account')
        self.assertEqual((data['audit'][0]['actor'], data['audit'][0]['record']), ('boss', 'stu1'))
        self.assertNotIn(NEW_PASSWORD, str(list(AuditLog.objects.values())))

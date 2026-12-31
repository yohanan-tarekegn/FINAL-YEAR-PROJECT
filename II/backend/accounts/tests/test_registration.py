import re
from datetime import timedelta

from django.core import mail
from django.core.cache import cache
from django.test import Client, TestCase, override_settings
from django.utils import timezone

from academic.models import Student
from accounts.models import AuditLog, User
from .helpers import PASSWORD, make_user

REG, VERIFY, RESEND, LOGIN, NOTICE = (f'/api/v1/auth/{p}/' for p in
                                      ('register', 'verify-email', 'resend-verification', 'login', 'registration-notice'))
FORM = {'email': 'New.Student@Example.test', 'full_name': 'New Student', 'password': 'a-Long-Test-Passphrase-1',
        'student_number': 'SAMPLE-9001', 'admission_year': 2025, 'study_stage': 'first_year', 'accept_visibility': True}


class RegistrationTests(TestCase):
    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)
        self.c = Client(enforce_csrf_checks=True)
        self.c.get('/api/v1/auth/csrf/')

    def post(self, url, data):
        return self.c.post(url, data, content_type='application/json', HTTP_X_CSRFTOKEN=self.c.cookies['csrftoken'].value)

    def link(self):
        return re.search(r'uid=([^&\s]+)&token=([^\s]+)', mail.outbox[-1].body).groups()

    def test_notice_is_public_and_lists_what_lecturers_see(self):
        res = Client().get(NOTICE)
        self.assertEqual(res.status_code, 200)
        self.assertIn('lecturer', ' '.join(res.json()['items']).lower())
        self.assertEqual([s['value'] for s in res.json()['study_stages']], ['first_year', 'pre_engineering', 'programme'])

    def test_register_creates_unverified_student_and_sends_link(self):
        before = timezone.now()
        res = self.post(REG, FORM)
        self.assertEqual(res.status_code, 201)
        user = User.objects.get(email='new.student@example.test')
        self.assertEqual(user.account_status, 'unverified')
        self.assertEqual(user.role_names, ['student'])
        student = Student.objects.get(user=user)
        self.assertEqual((student.student_number, student.study_stage), ('SAMPLE-9001', 'first_year'))
        self.assertGreaterEqual(student.visibility_accepted_at, before)
        self.assertIsNone(student.programme)
        self.assertEqual(mail.outbox[0].to, ['new.student@example.test'])
        self.assertNotEqual(user.password, FORM['password'])

    def test_cannot_log_in_before_verifying_then_can(self):
        self.post(REG, FORM)
        login = {'email': FORM['email'], 'password': FORM['password']}
        self.assertEqual(self.post(LOGIN, login).status_code, 403)
        uid, token = self.link()
        self.assertEqual(self.post(VERIFY, {'uid': uid, 'token': token}).status_code, 200)
        res = self.post(LOGIN, login)
        self.assertEqual((res.status_code, res.json()['role']), (200, 'student'))
        self.assertTrue(AuditLog.objects.filter(action='email_verified').exists())

    def test_link_works_once_and_bad_links_fail(self):
        self.post(REG, FORM)
        uid, token = self.link()
        self.assertEqual(self.post(VERIFY, {'uid': uid, 'token': 'wrong'}).status_code, 400)
        self.assertEqual(self.post(VERIFY, {'uid': 'zz', 'token': token}).status_code, 400)
        self.assertEqual(self.post(VERIFY, {'uid': uid, 'token': token}).status_code, 200)
        self.assertEqual(self.post(VERIFY, {'uid': uid, 'token': token}).status_code, 400)

    def test_expired_link_is_refused(self):
        self.post(REG, FORM)
        uid, token = self.link()
        with self.settings(PASSWORD_RESET_TIMEOUT=-1):
            self.assertEqual(self.post(VERIFY, {'uid': uid, 'token': token}).status_code, 400)

    def test_must_accept_the_visibility_notice(self):
        for value in (False, None, 'no'):
            res = self.post(REG, {**FORM, 'accept_visibility': value})
            self.assertEqual(res.status_code, 400)
        self.assertFalse(User.objects.exists())

    def test_input_is_validated_on_the_server(self):
        bad = [{'email': 'not-an-email'}, {'password': '12345678'}, {'study_stage': 'advisor'}, {'admission_year': 1800},
               {'admission_year': 2999}, {'student_number': '!!'}, {'full_name': '   '}, {'role': 'x', 'email': ''}]
        for change in bad:
            self.assertEqual(self.post(REG, {**FORM, **change}).status_code, 400, change)
        self.assertFalse(User.objects.exists())

    def test_cannot_choose_a_role_or_status(self):
        self.post(REG, {**FORM, 'role': 'head', 'account_status': 'active'})
        user = User.objects.get(email='new.student@example.test')
        self.assertEqual((user.role_names, user.account_status), (['student'], 'unverified'))

    def test_duplicate_student_number_is_refused_and_existing_email_is_not_revealed(self):
        self.post(REG, FORM)
        res = self.post(REG, {**FORM, 'email': 'other@example.test'})
        self.assertEqual((res.status_code, res.json()['detail']), (400, 'This student number is already registered.'))
        make_user('taken')  # an active account: the answer is the same as for a new address
        res = self.post(REG, {**FORM, 'email': 'taken@example.test', 'student_number': 'SAMPLE-9002'})
        self.assertEqual(res.status_code, 201)
        self.assertEqual(User.objects.filter(email='taken@example.test').count(), 1)
        self.assertEqual(Student.objects.count(), 1)

    def test_resend_is_generic_and_only_for_unverified(self):
        self.post(REG, FORM)
        mail.outbox.clear()
        make_user('active1')
        a = self.post(RESEND, {'email': FORM['email']})
        b = self.post(RESEND, {'email': 'nobody@example.test'})
        c = self.post(RESEND, {'email': 'active1@example.test'})
        self.assertEqual({a.status_code, b.status_code, c.status_code}, {200})
        self.assertEqual(a.json(), b.json())
        self.assertEqual(len(mail.outbox), 1)

    def test_rate_limited(self):
        codes = [self.post(REG, {**FORM, 'student_number': f'SAMPLE-{i}'}).status_code for i in range(7)]
        self.assertEqual(codes[5:], [429, 429])

    @override_settings(ALLOWED_REGISTRATION_EMAIL_DOMAINS=['hu.example.test'])
    def test_optional_domain_restriction(self):
        self.assertEqual(self.post(REG, FORM).status_code, 400)
        self.assertEqual(self.post(REG, {**FORM, 'email': 'a@hu.example.test'}).status_code, 201)

    def test_register_needs_csrf_token(self):
        res = Client(enforce_csrf_checks=True).post(REG, FORM, content_type='application/json')
        self.assertEqual(res.status_code, 403)

    def test_no_staff_self_registration_path(self):
        self.post(REG, {**FORM, 'role': 'registrar'})
        self.assertEqual(User.objects.get().role_names, ['student'])
        self.assertEqual(Student.objects.count(), 1)

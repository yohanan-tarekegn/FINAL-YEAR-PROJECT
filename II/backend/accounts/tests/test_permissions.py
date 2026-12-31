from django.test import Client, TestCase, override_settings

from accounts.tests.permission_urls import ROLES
from .helpers import make_user


@override_settings(ROOT_URLCONF='accounts.tests.permission_urls')
class RolePermissionTests(TestCase):
    def client_for(self, role):
        user = make_user(f'u_{role}', role=role)
        client = Client()
        client.force_login(user, backend='django.contrib.auth.backends.ModelBackend')
        return client

    def test_each_role_reaches_only_its_own_endpoint(self):
        for role in ROLES:
            client = self.client_for(role)
            for target in ROLES:
                res = client.get(f'/only-{target}/')
                self.assertEqual(res.status_code, 200 if target == role else 403, f'{role} -> {target}')

    def test_anonymous_gets_401_everywhere(self):
        client = Client()
        for path in [f'/only-{r}/' for r in ROLES] + ['/default/']:
            self.assertEqual(client.get(path).status_code, 401, path)

    def test_default_permission_is_authenticated_only(self):
        self.assertEqual(self.client_for('student').get('/default/').status_code, 200)

    def test_multi_role_endpoint(self):
        self.assertEqual(self.client_for('lecturer').get('/lecturer-or-head/').status_code, 200)
        self.assertEqual(self.client_for('head').get('/lecturer-or-head/').status_code, 200)
        self.assertEqual(self.client_for('registrar').get('/lecturer-or-head/').status_code, 403)
        self.assertEqual(self.client_for('student').get('/lecturer-or-head/').status_code, 403)

    def test_a_person_may_hold_several_roles(self):
        from accounts.models import Role, UserRole
        user = make_user('both', role='lecturer')
        UserRole.objects.create(user=user, role=Role.objects.get(role_name='head'))
        client = Client()
        client.force_login(user, backend='django.contrib.auth.backends.ModelBackend')
        self.assertEqual(client.get('/only-lecturer/').status_code, 200)
        self.assertEqual(client.get('/only-head/').status_code, 200)
        self.assertEqual(client.get('/only-student/').status_code, 403)

    def test_suspended_user_with_right_role_is_refused(self):
        user = make_user('s', role='registrar', status='suspended')
        client = Client()
        client.force_login(user, backend='django.contrib.auth.backends.ModelBackend')
        self.assertEqual(client.get('/only-registrar/').status_code, 401)

    def test_user_without_role_is_refused(self):
        user = make_user('nr', role=None)
        client = Client()
        client.force_login(user, backend='django.contrib.auth.backends.ModelBackend')
        for r in ROLES:
            self.assertEqual(client.get(f'/only-{r}/').status_code, 403)

from accounts.models import Role, User, UserRole

PASSWORD = 'test-only-Passw0rd!'  # fictional, tests only


def email_of(name):
    return f'{name}@example.test'


def make_user(username='tester', role=Role.STUDENT, status='active', password=PASSWORD):
    """`username` is only the local part of the email address; there is no username field in v6."""
    user = User.objects.create_user(email=email_of(username), full_name=f'Test {username}', password=password,
                                    account_status=status)
    if role:
        UserRole.objects.create(user=user, role=Role.objects.get(role_name=role))
    return user

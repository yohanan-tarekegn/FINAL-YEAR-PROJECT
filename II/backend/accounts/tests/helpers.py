from accounts.models import Role, User, UserRole

PASSWORD = 'test-only-Passw0rd!'  # fictional, tests only


def make_user(username='tester', role=Role.STUDENT, status='active', password=PASSWORD):
    user = User.objects.create_user(username=username, email=f'{username}@example.test',
                                    full_name=f'Test {username}', password=password, account_status=status)
    if role:
        UserRole.objects.create(user=user, role=Role.objects.get(role_name=role))
    return user

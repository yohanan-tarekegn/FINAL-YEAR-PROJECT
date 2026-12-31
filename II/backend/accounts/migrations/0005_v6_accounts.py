"""v6 revision, phase 1: four roles, login by email, account statuses, UserRole keyed by (user, role), AuditLog per Table 4.13."""
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

OLD_ROLES = ['admin', 'advisor', 'placement']
ROLE_ROWS = {
    'student': 'Enters and manages own academic data; uses predictions, advice, selection advice, planning and history.',
    'registrar': 'Publishes semester dates, the class timetable and the examination timetable.',
    'lecturer': 'Views course-level predictions, risk indicators and advice of students in assigned courses.',
    'head': 'Department head: publishes the department curriculum, creates course offerings and assigns lecturers.',
}


KEPT = []  # (user_id, role_name) pairs carried over from the old UserRole table; filled just before it is dropped


def remember_assignments(apps, schema_editor):
    UserRole = apps.get_model('accounts', 'UserRole')
    KEPT[:] = [(a.user_id, a.role.role_name) for a in UserRole.objects.select_related('role').exclude(role__role_name__in=OLD_ROLES)]


def restore_assignments(apps, schema_editor):
    """Keeps student, lecturer and head assignments. A person who only held a removed role (advisor, administrator or
    placement) keeps the account but is suspended, so nobody is deleted silently and nobody keeps access."""
    Role, UserRole, User = (apps.get_model('accounts', m) for m in ('Role', 'UserRole', 'User'))
    for user_id, role_name in KEPT:
        UserRole.objects.create(user_id=user_id, role=Role.objects.get(role_name=role_name))
    User.objects.filter(role_assignments__isnull=True).update(account_status='suspended')


def sync_roles(apps, schema_editor):
    Role = apps.get_model('accounts', 'Role')
    Role.objects.filter(role_name__in=OLD_ROLES).delete()  # their assignments went with the old UserRole table
    for name, description in ROLE_ROWS.items():
        Role.objects.update_or_create(role_name=name, defaults={'description': description})


class Migration(migrations.Migration):
    dependencies = [('accounts', '0004_notification')]

    operations = [
        migrations.RemoveField(model_name='user', name='username'),
        migrations.RemoveField(model_name='user', name='updated_at'),
        migrations.AlterField(model_name='user', name='account_status', field=models.CharField(
            choices=[('unverified', 'Unverified'), ('active', 'Active'), ('suspended', 'Suspended')],
            default='unverified', max_length=20)),
        migrations.RunPython(remember_assignments, migrations.RunPython.noop),
        migrations.DeleteModel(name='UserRole'),
        migrations.CreateModel(
            name='UserRole',
            fields=[
                ('pk', models.CompositePrimaryKey('user', 'role', blank=True, editable=False, primary_key=True, serialize=False)),
                ('assigned_at', models.DateTimeField(auto_now_add=True)),
                ('role', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='assignments', to='accounts.role')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='role_assignments', to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.RunPython(sync_roles, migrations.RunPython.noop),
        migrations.RunPython(restore_assignments, migrations.RunPython.noop),
        migrations.RenameField(model_name='auditlog', old_name='actor_user', new_name='user'),
        migrations.RenameField(model_name='auditlog', old_name='resource_type', new_name='entity_type'),
        migrations.RenameField(model_name='auditlog', old_name='resource_id', new_name='entity_id'),
        migrations.RenameField(model_name='auditlog', old_name='occurred_at', new_name='created_at'),
        migrations.RemoveField(model_name='auditlog', name='context_summary'),
    ]

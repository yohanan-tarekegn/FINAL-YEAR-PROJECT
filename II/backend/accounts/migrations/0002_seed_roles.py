from django.db import migrations

ROLES = [
    ('student', 'Student'),
    ('lecturer', 'Lecturer / Instructor'),
    ('advisor', 'Academic Advisor'),
    ('head', 'Department Head'),
    ('admin', 'System Administrator'),
    ('placement', 'Authorized Placement Personnel'),
]


def create_roles(apps, schema_editor):
    Role = apps.get_model('accounts', 'Role')
    for name, description in ROLES:
        Role.objects.get_or_create(role_name=name, defaults={'description': description})


class Migration(migrations.Migration):
    dependencies = [('accounts', '0001_initial')]
    operations = [migrations.RunPython(create_roles, migrations.RunPython.noop)]

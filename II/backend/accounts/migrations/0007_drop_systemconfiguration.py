"""Version 6 has no SystemConfiguration table. Its three kinds of value (pass mark, credit limit, deadline-crowding rule) now
come from Django settings (config/settings/base.py, ACADEMIC_RULES) and environment variables.

Nothing is lost silently: before the table is dropped, every stored value is compared with the value the settings now hold.
If a stored value differs, the migration stops and lists what to enter as environment variables; run it again afterwards."""
from decimal import Decimal

from django.conf import settings
from django.db import migrations

KEYS = {  # stored key -> environment variable that replaces it
    'minimum_pass_grade_points': 'MINIMUM_PASS_GRADE_POINTS',
    'workload_max_credits': 'WORKLOAD_MAX_CREDITS',
    'deadline_window_days': 'DEADLINE_WINDOW_DAYS',
    'deadline_window_max': 'DEADLINE_WINDOW_MAX',
}


def _same(stored, current):
    if current is None:
        return False
    try:
        return Decimal(stored) == Decimal(str(current))
    except Exception:
        return False


def check_values_are_in_settings(apps, schema_editor):
    SystemConfiguration = apps.get_model('accounts', 'SystemConfiguration')
    rules = getattr(settings, 'ACADEMIC_RULES', {})
    missing = [f'{KEYS[r.configuration_key]}={r.configuration_value}' for r in SystemConfiguration.objects.all()
               if r.configuration_key in KEYS and r.configuration_value not in ('', None)
               and not _same(r.configuration_value, rules.get(r.configuration_key))]
    if missing:
        raise RuntimeError('SystemConfiguration still holds values that the settings do not have. Set these environment variables, '
                           'then run migrate again: ' + ', '.join(missing))


class Migration(migrations.Migration):
    dependencies = [('accounts', '0006_v6_student_notifications')]
    operations = [
        migrations.RunPython(check_values_are_in_settings, migrations.RunPython.noop),
        migrations.DeleteModel(name='SystemConfiguration'),
    ]

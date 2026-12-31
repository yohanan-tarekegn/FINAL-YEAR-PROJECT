from django.core.management.base import BaseCommand, CommandError

from accounts import config_settings as cfg
from accounts.models import AuditLog, SystemConfiguration


class Command(BaseCommand):
    help = ('List, set or clear the academic settings the university has to supply (pass mark, workload limit, deadline rule). '
            'Until a value is set the website says "not configured". Example: set_configuration minimum_pass_grade_points 1.00')

    def add_arguments(self, parser):
        parser.add_argument('key', nargs='?', help='Setting name. Leave out to list all settings.')
        parser.add_argument('value', nargs='?', help='New value.')
        parser.add_argument('--clear', action='store_true', help='Remove the value (back to "not configured").')

    def handle(self, *args, key=None, value=None, clear=False, **opts):
        if not key:
            for k, spec in cfg.REGISTRY.items():
                self.stdout.write(f"{k} = {cfg.get_value(k) or '(not configured)'}\n    {spec['label']}. {spec['description']}")
            return
        if key not in cfg.REGISTRY:
            raise CommandError('Unknown setting. Run without arguments to list them.')
        if clear:
            SystemConfiguration.objects.filter(configuration_key=key).delete()
            AuditLog.record('configuration_cleared', None, 'SystemConfiguration')
            self.stdout.write(f'{key} cleared.')
            return
        if value is None:
            raise CommandError('Give a value, or use --clear.')
        try:
            stored = cfg.normalize(key, value)
        except ValueError as e:
            raise CommandError(str(e))
        SystemConfiguration.objects.update_or_create(configuration_key=key, defaults={'configuration_value': stored})
        AuditLog.record('configuration_changed', None, 'SystemConfiguration')
        self.stdout.write(f'{key} = {stored}')

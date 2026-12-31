from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from selection import loader


class Command(BaseCommand):
    help = ('Load the fields (stage 1) and Pre-Engineering departments (stage 2) with their criteria from a CSV file made from published '
            'university sources. All rows load, or none. Use --sample for fictional development data (DEBUG only).')

    def add_arguments(self, parser):
        parser.add_argument('csv_file', nargs='?')
        parser.add_argument('--sample', action='store_true')

    def handle(self, *args, **opts):
        if opts['sample']:
            if not settings.DEBUG:
                raise CommandError('Refusing to load sample options when DEBUG is off.')
            self.stdout.write(f'{loader.load_sample()} sample option(s) loaded.')
            return
        if not opts['csv_file']:
            raise CommandError('Give a CSV file, or use --sample.')
        try:
            with open(opts['csv_file'], newline='', encoding='utf-8-sig') as f:
                rows = loader.parse_csv(f)
        except OSError:
            raise CommandError('The file could not be read.')
        except loader.LoadError as e:
            raise CommandError('Nothing was loaded:\n' + '\n'.join(e.problems))
        self.stdout.write(f'{loader.load(rows)} option(s) loaded.')

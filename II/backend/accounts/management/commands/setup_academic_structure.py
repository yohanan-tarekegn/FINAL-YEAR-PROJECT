from django.core.management.base import BaseCommand

from academic.models import Department

# Table 3.2: prediction and study planning are available for CS first (once a model is approved).
DEPARTMENTS = [('CS', 'Computer Science', True), ('IT', 'Information Technology', False), ('IS', 'Information Systems', False)]


class Command(BaseCommand):
    help = ('Create the three departments of the Faculty of Informatics if they do not exist (safe to run again). '
            'Programmes are added by each department head in the app, so no programme names are invented here.')

    def handle(self, *args, **opts):
        made = 0
        for code, name, prediction in DEPARTMENTS:
            _, created = Department.objects.get_or_create(code=code, defaults={'name': name, 'prediction_enabled': prediction})
            made += created
        self.stdout.write(f'{made} department(s) created, {len(DEPARTMENTS) - made} already existed.')

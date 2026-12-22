"""Controlled system settings stored in SystemConfiguration (NFR-30). Only the keys below can be set."""
from decimal import Decimal, InvalidOperation

from django.conf import settings

from .models import SystemConfiguration

PASS_POINTS = SystemConfiguration.PASS_GRADE_POINTS
ADVANCED_DEPARTMENTS = 'advanced_feature_departments'

REGISTRY = {
    PASS_POINTS: {
        'label': 'Minimum passing grade points',
        'description': 'A course counts as passed when its final grade points reach this value. Leave it empty until the approved grading scale is available: until then no course is shown as passed or failed.',
        'kind': 'decimal',
    },
    ADVANCED_DEPARTMENTS: {
        'label': 'Departments with prediction and study planning',
        'description': 'Comma-separated department codes that get the advanced services (Table 3.2). Empty means no department. Not set means the built-in default.',
        'kind': 'departments',
    },
}


def get_value(key):
    row = SystemConfiguration.objects.filter(configuration_key=key).first()
    return row.configuration_value if row else None


def pass_threshold():
    raw = get_value(PASS_POINTS)
    try:
        return Decimal(raw) if raw is not None else None
    except InvalidOperation:
        return None


def advanced_departments():
    raw = get_value(ADVANCED_DEPARTMENTS)
    if raw is None:
        return list(settings.ADVANCED_FEATURE_DEPARTMENTS)
    return [c for c in raw.split(',') if c]


def normalize(key, raw):
    """Returns the value to store, or raises ValueError with a message for the administrator."""
    from academic.models import Department
    raw = '' if raw is None else str(raw).strip()
    kind = REGISTRY[key]['kind']
    if kind == 'decimal':
        try:
            value = Decimal(raw)
        except InvalidOperation:
            raise ValueError('Enter a number, for example 1.00.')
        if not value.is_finite() or value < 0 or value > Decimal('9.99'):
            raise ValueError('Enter a value from 0 to 9.99.')
        return f'{value:.2f}'
    codes = sorted({c.strip().upper() for c in raw.split(',') if c.strip()})
    known = set(Department.objects.values_list('department_code', flat=True))
    unknown = [c for c in codes if c not in known]
    if unknown:
        raise ValueError('Unknown department code: ' + ', '.join(unknown) + '.')
    return ','.join(codes)

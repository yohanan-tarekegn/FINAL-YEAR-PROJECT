"""Controlled system settings stored in SystemConfiguration (NFR-30). Only the keys below can be set, with
`python manage.py set_configuration` (the team enters values the university has not given yet; until then the UI says 'not configured')."""
from decimal import Decimal, InvalidOperation

from .models import SystemConfiguration

PASS_POINTS = SystemConfiguration.PASS_GRADE_POINTS
WORKLOAD_MAX_CREDITS = 'workload_max_credits'
DEADLINE_WINDOW_DAYS = 'deadline_window_days'
DEADLINE_WINDOW_MAX = 'deadline_window_max'

REGISTRY = {
    PASS_POINTS: {
        'label': 'Minimum passing grade points',
        'description': 'A course counts as passed when its final grade points reach this value. Leave it empty until the approved grading scale is available: until then no course is shown as passed or failed.',
        'kind': 'decimal', 'max': '9.99', 'places': 2,
    },
    WORKLOAD_MAX_CREDITS: {
        'label': 'Credit load that counts as a workload concern',
        'description': 'A student registered for more credits than this in one period gets a workload concern. The university has not given this value to the system, so leave it empty until it is approved: until then the total is shown without a warning.',
        'kind': 'decimal', 'max': '99.9', 'places': 1,
    },
    DEADLINE_WINDOW_DAYS: {
        'label': 'Deadline concentration: window in days',
        'description': 'Length of the window used to count assessment deadlines (for example 7). Works together with the next setting.',
        'kind': 'integer',
    },
    DEADLINE_WINDOW_MAX: {
        'label': 'Deadline concentration: most deadlines allowed in the window',
        'description': 'More deadlines than this inside the window counts as a concentration. Leave both deadline settings empty until the criterion is approved.',
        'kind': 'integer',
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


def number_setting(key):
    raw = get_value(key)
    try:
        return Decimal(raw) if raw not in (None, '') else None
    except InvalidOperation:
        return None


def normalize(key, raw):
    """Returns the value to store, or raises ValueError with a message for the team."""
    raw = '' if raw is None else str(raw).strip()
    kind = REGISTRY[key]['kind']
    if kind == 'decimal':
        try:
            value = Decimal(raw)
        except InvalidOperation:
            raise ValueError('Enter a number, for example 1.00.')
        top, places = Decimal(REGISTRY[key]['max']), REGISTRY[key]['places']
        if not value.is_finite() or value < 0 or value > top:
            raise ValueError(f'Enter a value from 0 to {top}.')
        if -value.as_tuple().exponent > places:
            raise ValueError(f'Use at most {places} decimal place' + ('s.' if places > 1 else '.'))
        return f'{value:.{places}f}'
    if kind == 'integer':
        if not raw.isdigit() or not 1 <= int(raw) <= 1000:
            raise ValueError('Enter a whole number from 1 to 1000.')
        return str(int(raw))

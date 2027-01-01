"""Academic rules the university has not given to the system (pass mark, credit limit, deadline-crowding rule).
The values live in settings.ACADEMIC_RULES (config/settings/base.py, from environment variables); nothing else holds them.
A rule that is None is "not configured" and the website says so instead of guessing."""
from decimal import Decimal

from django.conf import settings


def _rules():
    return settings.ACADEMIC_RULES


def pass_threshold():
    return _rules().get('minimum_pass_grade_points')


def workload_max_credits():
    return _rules().get('workload_max_credits')


def workload_min_credits():
    return _rules().get('workload_min_credits')


def difficult_courses_max():
    return _rules().get('difficult_courses_max')


def deadline_rule():
    """(days, most) or None when either half is missing."""
    days, most = _rules().get('deadline_window_days'), _rules().get('deadline_window_max')
    return (days, most) if days is not None and most is not None else None


def rules_are_sample():
    return bool(getattr(settings, 'ACADEMIC_RULES_ARE_SAMPLE', False))

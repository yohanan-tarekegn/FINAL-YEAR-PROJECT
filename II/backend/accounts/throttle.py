"""Rate limits kept in Django's cache. In production the cache is the database cache table (shared by every worker and
surviving restarts), so a limit cannot be dodged by reaching a different process."""
import hashlib

from django.conf import settings
from django.core.cache import cache


def _hash(scope, value):
    return f'{scope}:' + hashlib.sha256(value.lower().encode()).hexdigest()


def _count(key):
    return cache.get(key, 0)


def _hit(key, window):
    cache.add(key, 0, window)
    try:
        cache.incr(key)
    except ValueError:
        cache.set(key, 1, window)


def over_limit(scope, value, limit):
    return _count(_hash(scope, value)) >= limit


def hit(scope, value, window):
    _hit(_hash(scope, value), window)


# Failed logins per username (FR-09, section 4.2).
def is_blocked(username):
    return over_limit('login-fail', username, settings.LOGIN_MAX_FAILURES)


def record_failure(username):
    hit('login-fail', username, settings.LOGIN_FAILURE_WINDOW_SECONDS)


def reset(username):
    cache.delete(_hash('login-fail', username))

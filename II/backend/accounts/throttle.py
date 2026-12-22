import hashlib

from django.conf import settings
from django.core.cache import cache


def _key(username):
    return 'login-fail:' + hashlib.sha256(username.lower().encode()).hexdigest()


def is_blocked(username):
    return cache.get(_key(username), 0) >= settings.LOGIN_MAX_FAILURES


def record_failure(username):
    key = _key(username)
    cache.add(key, 0, settings.LOGIN_FAILURE_WINDOW_SECONDS)
    try:
        cache.incr(key)
    except ValueError:
        cache.set(key, 1, settings.LOGIN_FAILURE_WINDOW_SECONDS)


def reset(username):
    cache.delete(_key(username))

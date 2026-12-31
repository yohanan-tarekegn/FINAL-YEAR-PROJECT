import os

os.environ.setdefault('USE_SAMPLE_ACADEMIC_RULES', 'true')  # sample academic rules for local testing only

from .base import *  # noqa: F401,F403

DEBUG = True
# Development-only placeholder; any real deployment must set DJANGO_SECRET_KEY.
SECRET_KEY = SECRET_KEY or 'dev-only-not-a-secret'  # noqa: F405
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'testserver']
CACHES = {'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'  # reset links are printed in the server console

import os

os.environ.setdefault('USE_SAMPLE_ACADEMIC_RULES', 'true')  # tests start from the same sample rules as development

from .base import *  # noqa: F401,F403

SECRET_KEY = 'test-only-not-a-secret'
ALLOWED_HOSTS = ['testserver']
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}}
PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']  # fast, tests only
CACHES = {'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}
EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'

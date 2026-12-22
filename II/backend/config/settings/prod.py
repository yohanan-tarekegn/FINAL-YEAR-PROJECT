from django.core.exceptions import ImproperlyConfigured

from .base import *  # noqa: F401,F403

if not SECRET_KEY:  # noqa: F405
    raise ImproperlyConfigured('DJANGO_SECRET_KEY must be set.')
if not ALLOWED_HOSTS:  # noqa: F405
    raise ImproperlyConfigured('DJANGO_ALLOWED_HOSTS must be set.')

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')  # Render terminates HTTPS
SECURE_HSTS_SECONDS = 31536000

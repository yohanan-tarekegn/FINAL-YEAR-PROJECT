import os
from pathlib import Path

import dj_database_url
from decimal import Decimal, InvalidOperation

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', '')
DEBUG = False
ALLOWED_HOSTS = [h for h in os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(',') if h]
CSRF_TRUSTED_ORIGINS = [o for o in os.environ.get('DJANGO_CSRF_TRUSTED_ORIGINS', '').split(',') if o]

INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'rest_framework',
    'accounts',
    'academic',
    'planning',
    'predictions',
    'students',
    'selection',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'
WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    # DATABASE_URL points at Supabase PostgreSQL in production (TLS required there).
    'default': dj_database_url.config(default=f'sqlite:///{BASE_DIR / "db.sqlite3"}', conn_max_age=60),
}
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

AUTH_USER_MODEL = 'accounts.User'
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Session authentication. The session cookie is HttpOnly; the CSRF cookie must stay readable by the front end.
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
CSRF_COOKIE_SAMESITE = 'Lax'

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': ['accounts.authentication.CsrfSessionAuthentication'],
    'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.IsAuthenticated'],
    'DEFAULT_RENDERER_CLASSES': ['rest_framework.renderers.JSONRenderer'],
    'DEFAULT_PARSER_CLASSES': ['rest_framework.parsers.JSONParser'],
    'EXCEPTION_HANDLER': 'accounts.exceptions.api_exception_handler',
}

# Shared by every worker in production; dev and tests override it with a per-process cache. Run `createcachetable` once.
CACHES = {'default': {'BACKEND': 'django.core.cache.backends.db.DatabaseCache', 'LOCATION': 'django_cache'}}

# Password reset (FR-08): Django's time-limited tokens, mailed to the account's address.
PASSWORD_RESET_TIMEOUT = 60 * 60
RESET_MAX_REQUESTS = 5
RESET_WINDOW_SECONDS = 60 * 60
FRONTEND_URL = os.environ.get('FRONTEND_URL', 'http://localhost:5173')
DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL', 'no-reply@localhost')
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = os.environ.get('EMAIL_HOST', '')
EMAIL_PORT = int(os.environ.get('EMAIL_PORT', '587'))
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', '')
EMAIL_USE_TLS = True

# Sessions end after this long (12 hours unless SESSION_COOKIE_AGE_SECONDS says otherwise).
SESSION_COOKIE_AGE = int(os.environ.get('SESSION_COOKIE_AGE_SECONDS', str(12 * 60 * 60)))
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = 'same-origin'
X_FRAME_OPTIONS = 'DENY'

# Login rate limit: failed attempts per email address within the window.
LOGIN_MAX_FAILURES = 5
LOGIN_FAILURE_WINDOW_SECONDS = 15 * 60

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Addis_Ababa'  # naive times in uploaded schedules are read as local time
USE_TZ = True

# Student registration: leave empty to accept any valid email address, or list the allowed domains (comma separated).
ALLOWED_REGISTRATION_EMAIL_DOMAINS = [d.strip().lower() for d in os.environ.get('ALLOWED_REGISTRATION_EMAIL_DOMAINS', '').split(',') if d.strip()]

# Selection advice: an option is ranked only when at least this share of its criteria weight could be checked (a proposal, editable).
SELECTION_MIN_COVERAGE = os.environ.get('SELECTION_MIN_COVERAGE', '0.5')

# Selection advice rules (Table 4.8, "Selection advice"). The weights are SAMPLE values, configurable and to be confirmed with the
# departments; they are not university rules. Match = results x 50% + interests x 30% + strengths x 20% - 10 points if a stated weakness is
# important for the option. Where a student enters results from two sources, each source counts by the share below.
SELECTION_RULES = {
    'version': 'selection-rules-1-sample',
    'results': Decimal('0.5'), 'interests': Decimal('0.3'), 'strengths': Decimal('0.2'), 'weakness_penalty': Decimal('0.1'),
    'first_year_sources': {'grade_12': Decimal('0.5'), 'first_semester': Decimal('0.5')},
    'pre_engineering_sources': {'second_semester': Decimal('0.6'), 'first_semester': Decimal('0.4')},
    'entry_years': 3,          # the entry point estimate needs this many comparable past years (weights 1, 2, 3 from oldest to newest)
}

# Prediction service (a separate FastAPI app, called only from Django). Empty means "not configured": prediction requests then fail
# with a clear message and the rest of the system works as usual.
PREDICTION_SERVICE_URL = os.environ.get('PREDICTION_SERVICE_URL', '')
PREDICTION_SERVICE_KEY = os.environ.get('PREDICTION_SERVICE_KEY', '')
PREDICTION_SERVICE_TIMEOUT = float(os.environ.get('PREDICTION_SERVICE_TIMEOUT', '10'))


# Academic rules the university has not given to the system (the v6 documentation does not state them). This is the only place
# for these values. Each stays None ("not configured") until its environment variable is set, and the website then says so.
# USE_SAMPLE_ACADEMIC_RULES=true (development only, set by config.settings.dev) fills in the SAMPLE values below. They are
# placeholders for local testing, not university rules: replace them by setting the variables once the university confirms them.
def _rule(name, kind, sample):
    raw = os.environ.get(name, '').strip()
    if not raw and os.environ.get('USE_SAMPLE_ACADEMIC_RULES', '').lower() == 'true':
        return sample
    if not raw:
        return None
    try:
        return Decimal(raw) if kind == 'decimal' else int(raw)
    except (InvalidOperation, ValueError):
        raise ValueError(f'{name} must be a {"number" if kind == "decimal" else "whole number"}, not {raw!r}.')


ACADEMIC_RULES = {
    'minimum_pass_grade_points': _rule('MINIMUM_PASS_GRADE_POINTS', 'decimal', Decimal('1.00')),   # SAMPLE
    'workload_max_credits': _rule('WORKLOAD_MAX_CREDITS', 'decimal', None),
    'workload_min_credits': _rule('WORKLOAD_MIN_CREDITS', 'decimal', None),                        # optional; none: no lower limit is checked
    'difficult_courses_max': _rule('DIFFICULT_COURSES_MAX', 'int', 1),                             # SAMPLE: most hard courses in one semester                        # optional; none: total shown, no warning
    'deadline_window_days': _rule('DEADLINE_WINDOW_DAYS', 'int', None),                            # with the next one: deadline-crowding rule
    'deadline_window_max': _rule('DEADLINE_WINDOW_MAX', 'int', None),                              # most deadlines allowed in that many days
}
ACADEMIC_RULES_ARE_SAMPLE = os.environ.get('USE_SAMPLE_ACADEMIC_RULES', '').lower() == 'true'

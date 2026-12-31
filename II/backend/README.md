# Backend (Django + Django REST Framework)

The API for the Academic Intelligence system (documentation version 6). Python 3.13. The database is SQLite locally and PostgreSQL (Supabase) in production.

## Start it

Run everything in this folder (`II/backend`).

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt     # Windows: .venv\Scripts\pip
.venv/bin/python manage.py migrate
.venv/bin/python manage.py setup_academic_structure
.venv/bin/python manage.py seed_test_accounts --password <a-dev-only-password>
.venv/bin/python manage.py runserver
```

The API is then at http://localhost:8000/api/v1/. Start the front end too (see `../frontend/README.md`) and open http://localhost:5173.

- `setup_academic_structure` creates the CS, IT and IS departments (run once).
- `seed_test_accounts` makes one fictional account per role, all ending in `@example.test`, with the password you give. It works only in development (`DEBUG` on). The accounts are `selam.b` (CS student), `yonas.g` (IT student), `mulu.t` (lecturer), `abel.k` (department head) and `rahel.m` (registrar), each followed by `@example.test`.
- Emails (verification and password reset) are printed in this terminal in development.

## Other commands

```bash
.venv/bin/python manage.py test                                        # all tests (uses config.settings.test)
.venv/bin/python manage.py create_staff --role registrar --email E --full-name N   # real staff accounts at setup
.venv/bin/python manage.py load_selection_options FILE.csv             # fields and Pre-Engineering departments; --sample for fictional data
```

## Settings

`config.settings.dev` is the default; `.test` and `.prod` also exist. Copy `.env.example` to `.env` and see it for every variable. Production needs `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS` and `DATABASE_URL` (see `../DEPLOYMENT.md`).

Academic rules the university has not given yet (pass mark, credit limit, deadline rule) are environment variables read in `config/settings/base.py`. They stay "not configured" until set; development fills in labelled sample values.

The prediction service is optional. Without it, predictions answer "no approved model yet". To run it, see `../prediction_service/README.md` and set `PREDICTION_SERVICE_URL` and `PREDICTION_SERVICE_KEY`.

## Layout

```
config/        settings, URLs
accounts/      users, roles, login, registration, audit log, notifications
academic/      structure, student records, registrar, department-head and lecturer APIs
planning/      rule-based advice, study plans
predictions/   prediction requests, results, risk indicators
selection/     selection advice
students/      student pages (dashboard, data entry, progress, workload, history)
```

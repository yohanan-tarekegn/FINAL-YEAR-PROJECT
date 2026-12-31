# CLAUDE.md

## Project summary

AI-Powered Academic Intelligence & Student Performance Prediction System for Hawassa University (Faculty of Informatics: CS, IT, IS). It provides academic records, progress monitoring, workload analysis, advising, study planning, CS-only performance prediction with early warning, and rule-based two-stage field-selection guidance. It serves four roles: Student, Registrar, Lecturer, Department Head (version 6 of the documentation; the advisor, administrator and placement roles were removed). Students register themselves and verify their email; staff accounts are created at setup with `create_staff`. Login is by email address.

**The documentation is the specification:** `I/Final_Project_Documentation_v6.md` (mainly Chapter 3 requirements FR-01..FR-73 / NFR-01..NFR-37, and Chapter 4 design, security Table 4.1, and data dictionary Tables 4.2+). Do not add features or tables that are not in it. If something is unclear or contradictory, ask the user instead of guessing.

## Stack

- Frontend: React 19 + Vite, React Router, Chart.js (hosted on Vercel).
- Backend: Python, Django + Django REST Framework, modular monolith (hosted on Render).
- Database: Supabase managed PostgreSQL (TLS). No Docker, Nginx or Apache in the initial plan.
- Prediction module (later phase): pandas, NumPy, scikit-learn, running inside the backend.
- Auth: Django session authentication, Secure + HttpOnly cookies, CSRF protection.

## Folder layout

```
I/                         documentation (Final_Project_Documentation_v6.md is the spec)
II/frontend/               React + Vite app (see II/frontend/README.md)
  src/services/            the only files that call the API
  src/mocks/               sample data shaped like the data dictionary
II/prediction_service/    FastAPI prediction service (own requirements, called only by Django; no trained model yet, sample stub behind PREDICTION_ENABLE_SAMPLE_STUB)
II/backend/               Django + DRF: config/ (settings), accounts/ (users, roles, registration, email verification, audit, notifications),
                           academic/ (structure, student records, registrar, department-head and lecturer APIs), planning/ (advice, study plans),
                           predictions/ (requests, results, risk indicators), selection/ (selection advice), students/ (student pages)
CLAUDE.md
```

## Commands

Frontend (run in `II/frontend/`, Node 20.19+):

```
npm install
npm run dev        # http://localhost:5173, /api is proxied to http://localhost:8000
npm run build
```

`VITE_USE_MOCK=true` (default) uses sample data; set `VITE_USE_MOCK=false` in `.env` to call Django.

Backend (run in `II/backend/`; Python 3.13, `python -m venv .venv && .venv/bin/pip install -r requirements.txt`):

```
python manage.py migrate
python manage.py setup_academic_structure                      # creates the CS, IT and IS departments (CS prediction_enabled); run once
python manage.py seed_test_accounts --password <dev-only>   # one fictional account per role; DEBUG only
python manage.py load_selection_options FILE.csv            # fields and Pre-Engineering departments from published sources; --sample for fictional dev data
python manage.py runserver                                  # http://localhost:8000 (reset emails print in this console)
python manage.py create_staff --role registrar --email E --full-name N      # staff accounts at setup; see II/DEPLOYMENT.md
python manage.py test                                       # uses config.settings.test automatically
# Prediction service (run in II/prediction_service/): see its README; Django needs PREDICTION_SERVICE_URL and PREDICTION_SERVICE_KEY
```

Settings: `config.settings.dev` (default), `.test`, `.prod` (needs `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DATABASE_URL`; see `.env.example`). Roles are `student, registrar, lecturer, head` (a person may hold several); protect views with `accounts.permissions.role_required(...)`.

## Rules

- **Django checks permissions on every request.** Role-based and department-aware checks happen in the backend for every API request and every requested record. Frontend route guards and hidden menu items only choose what to show; they are never authorization.
- **Predictions are stored and shown separately from official results.** Never write a prediction into official result/grade tables, never present one as a grade, and always store model version and generation date with it. The UI shows estimates as dashed, official results as solid. Selection-guidance recommendations are likewise kept separate from official placement decisions.
- **Never commit secrets or real student data. Use made-up data only.** Secrets (`SECRET_KEY`, DB URL, passwords) come from environment variables; commit only `.env.example` with placeholders. Test accounts and fixtures use fictional names and passwords that exist only for local development.
- Follow the data dictionary (Tables 4.2+) for names and types; identifiers are UUIDs.
- Validate all input on the server; error messages must not leak internals; passwords are stored only as Django salted hashes.
- Record important actions (login, role changes, record changes) in the audit log.
- Follow the frontend README: the `/api/v1/...` paths there are proposals; if they change, update `II/frontend/src/services` and the README together.
- Academic rules the documentation does not give (for example the pass mark) are never inferred. They live in `ACADEMIC_RULES` in `config/settings/base.py` (environment variables `MINIMUM_PASS_GRADE_POINTS`, `WORKLOAD_MAX_CREDITS`, `DEADLINE_WINDOW_DAYS`, `DEADLINE_WINDOW_MAX`), nowhere else in the code, and the UI says "not configured" until set. Only development (`USE_SAMPLE_ACADEMIC_RULES`) fills in labelled sample values. v6 has no configuration table.
- **Scope for now: the core website only.** There is no training data yet, so no machine-learning model is built or trained. Prediction and AI advising stay as empty states ("no approved model yet"); only the rule-based parts (progress, workload, advising records, study planning, selection guidance rules) are built. The prediction tables exist, but nothing writes to them except the labelled dev sample.

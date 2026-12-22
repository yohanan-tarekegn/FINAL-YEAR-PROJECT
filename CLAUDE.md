# CLAUDE.md

## Project summary

AI-Powered Academic Intelligence & Student Performance Prediction System for Hawassa University (Faculty of Informatics: CS, IT, IS). It provides academic records, progress monitoring, workload analysis, advising, study planning, CS-only performance prediction with early warning, and rule-based two-stage field-selection guidance. It serves six roles: Student, Lecturer/Instructor, Academic Advisor, Department Head, System Administrator, Authorized Placement Personnel.

**The documentation is the specification:** `I/Final_Project_Documentation_v5.md` (mainly Chapter 3 requirements FR-01..FR-105 / NFR-01..NFR-50, and Chapter 4 design, security Table 4.1, and data dictionary Tables 4.2+). Do not add features or tables that are not in it. If something is unclear or contradictory, ask the user instead of guessing.

## Stack

- Frontend: React 19 + Vite, React Router, Chart.js (hosted on Vercel).
- Backend: Python, Django + Django REST Framework, modular monolith (hosted on Render).
- Database: Supabase managed PostgreSQL (TLS). No Docker, Nginx or Apache in the initial plan.
- Prediction module (later phase): pandas, NumPy, scikit-learn, running inside the backend.
- Auth: Django session authentication, Secure + HttpOnly cookies, CSRF protection.

## Folder layout

```
I/                         documentation (Final_Project_Documentation_v5.md is the spec)
II/frontend/               React + Vite app (see II/frontend/README.md)
  src/services/            the only files that call the API
  src/mocks/               sample data shaped like the data dictionary
II/backend/               Django + DRF: config/ (settings), accounts/ (users, roles, auth, admin accounts, audit),
                           academic/ (structure and records), planning/ (study plans), predictions/ (stored estimates),
                           students/ (student dashboard), lecturer/, advising/, placement/ (selection guidance, rule-based), reports/ (aggregated reports, no tables)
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
python manage.py seed_test_accounts --password <dev-only>   # one fictional account per role; DEBUG only
python manage.py runserver                                  # http://localhost:8000 (reset emails print in this console)
python manage.py create_first_admin --username U --email E --full-name N   # production bootstrap; see II/DEPLOYMENT.md
python manage.py test                                       # uses config.settings.test automatically
```

Settings: `config.settings.dev` (default), `.test`, `.prod` (needs `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DATABASE_URL`; see `.env.example`). Roles are `student, lecturer, advisor, head, admin, placement`; protect views with `accounts.permissions.role_required(...)`.

## Rules

- **Django checks permissions on every request.** Role-based and department-aware checks happen in the backend for every API request and every requested record. Frontend route guards and hidden menu items only choose what to show; they are never authorization.
- **Predictions are stored and shown separately from official results.** Never write a prediction into official result/grade tables, never present one as a grade, and always store model version and generation date with it. The UI shows estimates as dashed, official results as solid. Selection-guidance recommendations are likewise kept separate from official placement decisions.
- **Never commit secrets or real student data. Use made-up data only.** Secrets (`SECRET_KEY`, DB URL, passwords) come from environment variables; commit only `.env.example` with placeholders. Test accounts and fixtures use fictional names and passwords that exist only for local development.
- Follow the data dictionary (Tables 4.2+) for names and types; identifiers are UUIDs.
- Validate all input on the server; error messages must not leak internals; passwords are stored only as Django salted hashes.
- Record important actions (login, role changes, record changes) in the audit log.
- Follow the frontend README: the `/api/v1/...` paths there are proposals; if they change, update `II/frontend/src/services` and the README together.
- Academic rules the documentation does not give (for example the pass mark) are never inferred. They live in `SystemConfiguration` (`minimum_pass_grade_points`) and the UI says "not configured" until set. Only the dev seed sets a labelled sample value.
- **Scope for now: the core website only.** There is no training data yet, so no machine-learning model is built or trained. Prediction and AI advising stay as empty states ("no approved model yet"); only the rule-based parts (progress, workload, advising records, study planning, selection guidance rules) are built. The prediction tables exist, but nothing writes to them except the labelled dev sample.

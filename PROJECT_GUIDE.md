# Project Guide: AI-Powered Academic Intelligence & Student Performance Prediction System

Hawassa University, Faculty of Informatics (Computer Science, Information Technology, Information Systems).

This guide describes the web app as it stands after the version 6 revision. The specification is `I/Final_Project_Documentation_v6.md`; when this guide and the specification disagree, the specification wins and the guide should be fixed.

## 1. What it is

A web system that helps students understand and plan their studies. It serves four roles:

| Role | Used for |
|---|---|
| Student | Registers and verifies their email, enters their own courses, marks, grades, deadlines and optional external factors, then gets progress, workload, study plan, rule-based advice, selection advice, notifications and (CS only) estimates |
| Registrar | Academic periods, class and examination timetables (form or file upload), publishing a schedule |
| Lecturer | Course offerings assigned to them, their students, and course-level prediction and advice history |
| Department head | Curriculum versions, courses and prerequisites, course offerings and lecturer assignment |

Staff accounts are created at setup with `create_staff`; students register themselves. Login is by email address. A person may hold several roles.

Key ideas:
- **Everything a student enters is student-reported.** There are no official records, and student numbers are not verified.
- **Estimates are not grades.** Predictions are stored apart, carry the model version and date, and are drawn dashed.
- **The prediction model does not exist yet.** There is no training data. Predictions show "no approved model yet". A labelled dev stub (`sample-0.1`) can be switched on for development only.
- **External factors are private by default.** Only category and level (1 to 3) are stored, no free text. A lecturer sees one only if the student shared it; otherwise a "private reason" marker.
- **Registrar and department head see no student data.** A lecturer sees only course-level history for students in currently assigned offerings, and each view is audited.

## 2. Architecture

```
Browser (React + Vite, Vercel)  --/api-->  Django + DRF (Render)  --->  PostgreSQL (Supabase)
                                                  |
                                                  +--->  FastAPI prediction service (own deployment, called only by Django)
```

Django session authentication with Secure, HttpOnly cookies and CSRF protection. The prediction service holds no student data, never receives names, emails or student numbers, and is reached with a secret key from an environment variable. If it is down, the request is marked failed and the rest of the app works.

## 3. Repository layout

```
I/                       documentation (v6 is the specification)
II/frontend/             React app (see II/frontend/README.md)
II/backend/              Django project
  accounts/              users, roles, login, registration, email verification, password reset, audit log, notifications, settings
  academic/              departments, programmes, curricula, courses, offerings, periods, timetables, student records,
                         registrar, department-head and lecturer APIs
  planning/              rule-based advice, study plans, scheduling
  predictions/           prediction requests and results, risk indicators, service client
  selection/             selection advice (fields in the first year, departments after Pre-Engineering)
  students/              student pages: dashboard, data entry, progress, workload, history
II/prediction_service/   FastAPI service (own requirements and README)
II/DEPLOYMENT.md         Supabase, Render, Vercel
```

## 4. Running it locally

Backend (Python 3.13):

```
cd II/backend
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py setup_academic_structure
.venv/bin/python manage.py seed_test_accounts --password <dev-only>
.venv/bin/python manage.py runserver
```

Frontend (Node 20.19+): `cd II/frontend && npm install && VITE_USE_MOCK=false npm run dev`, then open http://localhost:5173.

Tests: `cd II/backend && .venv/bin/python manage.py test`; frontend build check: `npm run build`; prediction service: see its README.

Settings are `config.settings.dev` (default), `.test`, `.prod`. `.env.example` lists the variables. Password-reset and verification emails print in the runserver console in development.

## 5. Test accounts and a short tour

`seed_test_accounts` (development only) creates fictional accounts ending in `@example.test`, all with the password you chose, marked as sample data:

| Email | Role | Try |
|---|---|---|
| `selam.b` | Student, CS | Dashboard, My Academic Data, Predictions, Advice, Selection Advice, History, Progress, Workload, Study Plan, Notifications |
| `yonas.g` | Student, IT | Progress and workload work; predictions and study plan are refused for IT |
| `mulu.t` | Lecturer | My Courses, My Students, Prediction and Advice History |
| `abel.k` | Department head | Curriculum, Courses and Prerequisites, Lecturer Assignment |
| `rahel.m` | Registrar | Academic Periods, timetables, Publish Schedule |

1. As `selam.b`, open Advice and ask for course advice. It lists the reasons and appears under History; a notification arrives.
2. As `mulu.t`, open Prediction and Advice History. You see the course-level items for `selam.b`; an unshared external factor shows only as "private reason".
3. As `selam.b`, visit `/registrar/academic-periods`. The page turns you away, and the API would answer 403.

## 6. Rules the code follows

- Django checks the role, department and record ownership on every request; the front end only chooses what to show.
- Predictions are never written into result tables, never shown as grades, and always carry model version and date.
- Lists that can grow (history, notifications, timetables, curricula, courses, offerings) come a page at a time: `?page=` and `?page_size=` (at most 100), with a `paging` block in the answer (NFR-08).
- Input is validated on the server; error messages do not leak internals; passwords are salted hashes.
- Important actions go to the audit log (logins, role and staff creation, schedule and curriculum changes, assignments, record changes, advice, predictions, lecturer views of student history). The log keeps no free-form detail.
- Academic rules the university has not given are never inferred. Rules still missing stay "not configured". They are environment variables read in one place (`ACADEMIC_RULES` in `config/settings/base.py`): `MINIMUM_PASS_GRADE_POINTS`, `WORKLOAD_MAX_CREDITS`, `DEADLINE_WINDOW_DAYS`, `DEADLINE_WINDOW_MAX`. Development fills in labelled sample values.
- No secrets or real student data in the repository.

## 7. Known limits and open questions

- No prediction model: the "at risk" grade, the risk threshold, the field and department weights and minimum scores, and the pass mark must come from the university or the team. The dev seed uses clearly labelled sample values.
- Whether only university email addresses may register is not decided: set `ALLOWED_REGISTRATION_EMAIL_DOMAINS` to restrict it.
- Selection advice reads options loaded with `load_selection_options` (published sources); `--sample` loads fictional development data.
- The free Render plan sleeps when idle; backups are Supabase's.

## 8. Adding the prediction model later

Train and evaluate it outside the web app, with approved data. Put it in `II/prediction_service` (the service loads it at start), add a `PredictionModel` and an approved `ModelVersion` row with its risk threshold, and keep `PREDICTION_ENABLE_SAMPLE_STUB` unset in production. The request flow, risk indicators, early warnings and notifications already exist.

## 9. Deployment

See `II/DEPLOYMENT.md` for the steps, the variables for each dashboard and the security checklist.

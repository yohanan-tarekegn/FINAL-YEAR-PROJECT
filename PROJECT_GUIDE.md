# Project Guide: AI-Powered Academic Intelligence & Student Performance Prediction System

Hawassa University, Faculty of Informatics (Computer Science, Information Technology, Information Systems).

This guide explains what the web app is, how it is built, how to run it, what is finished, and what is not. It describes the code as it stands on `main`. The specification is still `I/Final_Project_Documentation_v5.md`; when this guide and the specification disagree, the specification wins and the guide should be fixed.

**Contents**

1. [What it is](#1-what-it-is)
2. [Status at a glance](#2-status-at-a-glance)
3. [Architecture](#3-architecture)
4. [Repository layout](#4-repository-layout)
5. [Running it locally](#5-running-it-locally)
6. [Test accounts and a guided tour](#6-test-accounts-and-a-guided-tour)
7. [Backend in detail](#7-backend-in-detail)
8. [Frontend in detail](#8-frontend-in-detail)
9. [Rules the code follows](#9-rules-the-code-follows)
10. [Unfinished features and known limits](#10-unfinished-features-and-known-limits)
11. [Design choices that are mine, not the specification's](#11-design-choices-that-are-mine-not-the-specifications)
12. [Adding the prediction models later](#12-adding-the-prediction-models-later)
13. [Deployment](#13-deployment)
14. [Troubleshooting](#14-troubleshooting)

---

## 1. What it is

A web system for academic records and decision support. It serves six roles:

| Role | Used for |
|---|---|
| Student | Own records, progress, workload, study plan, advising guidance, predictions (when a model exists), field selection guidance |
| Lecturer / Instructor | Own course offerings, class lists, assessments, entering scores, results |
| Academic Advisor | Assigned advisees' progress and workload, advising sessions, recommendations |
| Department Head | Department dashboard, aggregated reports, programme overview, monitoring |
| System Administrator | Accounts, academic structure, system settings, audit log, CSV data import |
| Authorized Placement Personnel | Selection cycles, field catalogue, policies, evaluations, official decisions, placement reports |

Two ideas run through everything:

- **Official records and estimates are kept apart.** Grades and results are official. Predictions and selection advice are estimates or advice, stored in separate tables and drawn differently (dashed) in the UI.
- **Rules the university has not given are never guessed.** The pass mark, workload limit and similar settings stay "not configured" until an administrator enters them.

**Scope today: the core website only.** There is no training data yet, so no machine-learning model exists. Prediction and AI advising are empty states. Everything rule-based is built.

## 2. Status at a glance

| Phase | Area | Status |
|---|---|---|
| 1 | Login, roles, sessions, CSRF | Done |
| 2 | Administrator account management | Done |
| 3 | Student dashboard | Done |
| 4 | Student records pages (profile, records, courses, progress) | Done |
| 5 | Admin: academic structure, system configuration, audit log, roles overview | Done |
| 6 | Admin: CSV data import | Done |
| 7 | Lecturer workspace | Done |
| 8 | Advising (rule-based) and advisor workspace | Done |
| 9 | Workload analysis and notifications | Done |
| 10 | Study planner | Done |
| 11 | Predictions pages | Done as empty states only (no model) |
| 12 | Selection guidance and placement workspace | Done (rule-based; see limits) |
| 13 | Reports and department head workspace | Done for head and placement; four role report pages not built |
| 14 | Password reset, shared rate limits, hardening, deployment setup | Done; never deployed or tested with a real mailbox |

Automated checks: 213 backend tests pass (`python manage.py test`). The frontend builds (`npm run build`). There are no automated frontend tests (see section 10).

## 3. Architecture

```
Browser (React 19 + Vite, React Router, Chart.js)
   |  HTTPS, JSON, session cookie + CSRF header
   v
Django 5.2 + Django REST Framework  (modular monolith, /api/v1/...)
   |  Django ORM (parameterized queries)
   v
PostgreSQL (Supabase in production, SQLite file for local use)
```

- The frontend never talks to the database. Only the files in `II/frontend/src/services/` call the API.
- Authentication is Django session authentication: an HttpOnly session cookie plus a CSRF token the frontend sends in `X-CSRFToken`.
- **Every API request is authorized in the backend** (role and department checks on the request and on each requested record). Frontend route guards and hidden menu items only decide what to show.
- Production plan: frontend on Vercel, API on Render, database on Supabase. Locally you need none of them.
- Prediction (later): pandas, NumPy and scikit-learn would run inside the backend. Not built yet.

## 4. Repository layout

```
I/                          Documentation. Final_Project_Documentation_v5.md is the specification.
II/frontend/                React + Vite app (README.md lists the API endpoints each page uses)
  src/App.jsx               Route table: every menu path maps to a page here
  src/config/navigation.js  Menus per role (path, label, icon)
  src/services/             The only files that call the API
  src/mocks/                Sample data for preview mode
  src/pages/                Pages grouped by role: admin, advisor, auth, department, landing,
                            lecturer, placement, student; shared: Notifications, Workload, Predictions
  src/components/           Shared UI (ui.jsx, ReportTable, GpaChart, ProtectedRoute)
  vercel.json               Vercel rewrite of /api to the backend
II/backend/                 Django + DRF
  config/                   Settings (base, dev, test, prod) and root URLs
  accounts/                 Users, roles, login, password reset, admin accounts, audit log, settings, notifications
  academic/                 Structure and records, admin structure API, CSV importer
  students/                 Student dashboard, records, workload analysis
  planning/                 Study plans, availability, scheduler
  predictions/              Stored estimates (tables only) and the read-only summary
  advising/                 Advisor assignments, sessions, recommendations, rule-based guidance
  lecturer/                 Lecturer workspace
  placement/                Selection guidance and placement workspace
  reports/                  Aggregated reports (no tables of its own)
II/DEPLOYMENT.md            Supabase, Render and Vercel steps and the security checklist
render.yaml                 Render blueprint
CLAUDE.md                   Rules and commands for the AI assistant that built this
PROJECT_GUIDE.md            This file
```

## 5. Running it locally

No Supabase, Render or Vercel account is needed. The backend uses a local SQLite file by default.

**Requirements:** Python 3.12 or newer (the project targets 3.13), Node 20.19 or newer.

### 5.1 Backend (terminal 1)

```bash
cd II/backend
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_test_accounts --password Dev-Only-Pass-123
.venv/bin/python manage.py runserver
```

- The API runs at http://localhost:8000.
- `seed_test_accounts` creates one fictional account per role plus sample records. It refuses to run unless `DEBUG` is on (the default dev settings). The password is yours to choose and exists only in your local database.
- Password-reset emails are printed in this terminal in development.
- To start from scratch: stop the server, delete `II/backend/db.sqlite3`, then run `migrate` and `seed_test_accounts` again.

### 5.2 Frontend (terminal 2)

```bash
cd II/frontend
npm install
printf 'VITE_USE_MOCK=false\n' > .env.local
npm run dev
```

Open http://localhost:5173/login. `/api` is proxied to http://localhost:8000.

`VITE_USE_MOCK=true` (the default when the variable is unset) runs the site on built-in sample data without Django. Only the first pages use it. Pages added later work only against the backend and say so when it is off.

### 5.3 Checks

```bash
cd II/backend && .venv/bin/python manage.py test      # 213 tests
cd II/frontend && npm run build
```

## 6. Test accounts and a guided tour

All seeded accounts use the password you passed to `seed_test_accounts`. Names and numbers are fictional.

| Username | Role | Worth opening |
|---|---|---|
| `selam.b` | Student, CS | Dashboard, Records, Progress, Advising, Workload, Study Plan, Predictions, Selection Guidance, Notifications |
| `yonas.g` | Student, IT | Stage Two guidance (recorded as Pre-Engineering). Predictions are not offered for IT. |
| `mulu.t` | Lecturer | Courses, class lists, assessments, scores, results |
| `hana.g` | Advisor | Advisee progress and workload, sessions, recommendations, predictions |
| `abel.k` | Department head | Dashboard, reports with CSV export, programmes, monitoring |
| `dawit.a` | Administrator | Accounts, structure, configuration, audit, import, roles |
| `rahel.m` | Placement personnel | Cycles, catalogue, policy versions, evaluations, decisions, reports |

A short tour:

1. As `selam.b`, open **Selection Guidance**, add two fields and press **Get guidance**. You get advice marked "Advice only" with the policy version. As `rahel.m`, open **Eligibility Evaluations**, review it and record a decision. Back as `selam.b`, the official decision shows separately from the advice.
2. As `dawit.a`, open **Configuration**. The pass mark is a labelled sample value and the credit limit is not set. As `abel.k`, a report shows "passed" counts only while the pass mark is set. Clear it and the report says "not configured".
3. As `selam.b`, open **Predictions**: a labelled sample estimate appears dashed. It is dev sample data, not a model.
4. As `selam.b`, visit `/admin/accounts`. You are turned away; the backend would refuse the API calls as well.
5. Use **Forgot your password?** with `selam.b@example.test`. Copy the `reset-password?uid=...` link from the backend terminal.
6. As `dawit.a`, open **Audit log** to see the logins, decisions, exports and the reset.

## 7. Backend in detail

All endpoints live under `/api/v1/`. Anonymous callers get 401; a signed-in user of the wrong role gets 403. A record that exists but is not yours (another student's data, another lecturer's course, an advisee you are not assigned) answers 404 so its existence is not revealed.

### 7.1 `accounts`

- Models: `User` (UUID key, custom), `Role`, `UserRole`, `AuditLog` (append-only), `SystemConfiguration`, `Notification`.
- Roles are `student, lecturer, advisor, head, admin, placement`. Views are protected with `accounts.permissions.role_required(...)`.
- **Auth:** `auth/csrf/`, `auth/login/`, `auth/logout/`, `auth/me/`, `auth/password-reset/`, `auth/password-reset/confirm/`.
- **Admin:** `admin/accounts/` (list, create, update, suspend, `<id>/send-reset/`), `admin/roles/`, `admin/configuration/<key>/`, `admin/audit/`.
- **Notifications:** `notifications/`, `<id>/read/`, `read-all/` (own only).
- **System settings** (`admin/configuration/`): `minimum_pass_grade_points`, `advanced_feature_departments` (default `CS`), `workload_max_credits`, `deadline_window_days`, `deadline_window_max`. Unset means "not configured".
- **Login rate limit:** 5 failures per username in 15 minutes. **Reset requests:** 5 per address per hour. Both are stored in the cache (database cache table in production).
- **Audit log:** logins, failures, account and role changes, configuration changes, imports, assessment and score changes, advising records, placement actions, exports, password changes. It never holds passwords or tokens.
- Management commands: `seed_test_accounts` (dev only), `create_first_admin` (production bootstrap).

### 7.2 `academic`

- Models: `Department`, `Programme`, `Student`, `Staff`, `AcademicPeriod`, `Course`, `CourseOffering`, `CurriculumVersion`, `CurriculumCourse`, `Prerequisite`, `Registration`, `TimetableEvent`, `Assessment`, `AssessmentResult`, `CourseResult`, `SemesterSummary`.
- **Admin structure API** `admin/structure/{departments,programmes,courses,periods,curricula,curriculum-courses,prerequisites,offerings,timetable-events,instructors}/`. Records with history are deactivated or closed, not deleted. Only one academic period can be open. A curriculum version that students use is locked. Prerequisite cycles are rejected.
- **CSV import** `admin/imports/`: kinds `registrations`, `results`, `summaries`. Every row is validated; valid rows are saved in one transaction, rejected rows are reported, nothing is overwritten. Limit 5000 rows or 2 MB. Sending `commit: false` only checks the file.

### 7.3 `students`

- `students/me/{dashboard,profile,records,courses,progress,workload}/` and, from other apps, `me/advising/`, `me/study-plan/`, `me/predictions/`, `me/selection/`.
- Each returns only the signed-in student's data.
- **Progress:** outstanding courses, passed or failed status (only when the pass mark is configured), repeats.
- **Workload** (`workload.py`): total credits, timetable overlaps, exam clashes, deadlines in the next window, repeated courses, prerequisite issues, section suggestions. A "concern" is raised only when the matching criterion is configured; otherwise the page shows the facts and says the limit is not set.
- Advanced features (workload, study plan, predictions) are enabled only for students whose department is in `advanced_feature_departments` (CS by default).

### 7.4 `planning`

- Models: `StudyPlan`, `StudyPlanItem`, `StudyAvailability`.
- `students/me/study-plan/`, `.../items/`, `.../availability/`, and `PATCH study-plan-items/<id>/`.
- Task states follow the specification's lifecycle (not started, in progress, deferred, completed, cancelled). Completed and cancelled are final.
- `scheduler.py` places tasks into the student's weekly availability slots, earliest deadline first, over an 8-week horizon, and reports problems (no duration, overdue, no availability, unscheduled, late, overloaded weeks).

### 7.5 `advising`

- Models: `AdvisorAssignment`, `AdvisingSession`, `AdvisingRecommendation`.
- **Student:** `students/me/advising/` and `.../guidance/`. Rule-based topics (outstanding courses, prerequisites, repeats, progress) with the basis shown. When a rule cannot answer, the page refers the student to their advisor. Session summaries are hidden from students.
- **Advisor** `advisor/{dashboard,advisees,advisees/<id>/progress|workload|predictions,sessions,recommendations}/`: only currently assigned students; others answer 404.
- **Admin:** `admin/structure/advisor-assignments/` (same department, role advisor, no overlap, ended by date, never deleted).
- Recommendations notify the student.

### 7.6 `lecturer`

- `lecturer/{dashboard,courses,courses/<id>/,courses/<id>/assessments/,assessments/<id>/,assessments/<id>/scores/,results/}/`.
- A lecturer reaches only offerings assigned to them. Scores must be between 0 and the assessment weight, with 2 decimals, saved all or nothing; they can be changed but not removed. A closed period is read-only.

### 7.7 `predictions`

- Tables (specification Table 4.6): `PredictionModel`, `ModelVersion`, `PredictionRun`, `PredictionResult`.
- Read-only summaries: `students/me/predictions/` and `advisor/advisees/<id>/predictions/`. They return only completed runs of an **approved** model version. With none, the response says no model is available.
- Nothing in the application writes to these tables. Only the dev seed adds a labelled sample.

### 7.8 `placement`

- Models: `PlacementCycle`, `AcademicField`, `EngineeringProgrammeOption`, `EligibilityPolicy`, `PolicyVersion`, `StudentFieldSelection`, `StudentPreference`, `EligibilityEvaluation`, `PlacementRecommendation`, `PlacementDecision`.
- **Student** `students/me/selection/`, `.../preferences/` (ranked list), `.../evaluate/`.
- **Placement personnel only** `placement/{cycles,fields,engineering-options,policies,policy-versions,selections,decisions}/`, read-only `evaluations/`, and `student-choices/`. Administrators have no route to these.
- **How guidance works** (`guidance.py`): the system does **not** decide eligibility, because the specification stores the criteria as policy text, not as rules. It refuses to evaluate (a "blocked" evaluation with reasons) unless the policy version is verified, has a source reference and is in effect, the cycle stage is open, a catalogue exists and the student saved preferences. When it can evaluate, it stores an advisory comparison with the policy version and the student's official results, and the outcome is always "needs review".
- **Stage Two** is only for students recorded as having selected Pre-Engineering. Anyone else gets 403.
- **Official decisions** (approved, not approved, deferred) are entered only by placement personnel, are final once approved or not approved, and notify the student. Used policy versions are locked apart from their end date and verification.

### 7.9 `reports`

- No tables. Reports are computed from official records when asked and contain counts and averages only, with no student names or numbers.
- **Head:** `department/{dashboard,programmes,filters}/` and `department/reports/<registrations|programmes|workload|monitoring|prediction-evaluation>/?period=&programme=&course=`. The department comes from the head's own staff record, never from the request.
- **Placement:** `placement/reports/<cycles|fields>/?cycle=`.
- Add `?export=csv` for a CSV file (audited; cells starting with `=`, `+`, `-`, `@` are neutralised so spreadsheets do not run them).

### 7.10 Settings

`config/settings/base.py` holds the shared settings. `dev.py` (default) uses SQLite, an in-memory cache and the console email backend. `test.py` is used automatically by `manage.py test`. `prod.py` requires `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DATABASE_URL` and `EMAIL_HOST`, and turns on secure cookies, HTTPS redirect and HSTS. `.env.example` lists the variables with placeholders. Real values go in the hosting dashboards, never in the repository.

## 8. Frontend in detail

- **Entry:** `src/App.jsx` has a `PAGES` table mapping every menu path to a page component. A menu item without an entry shows `NotBuiltPage`.
- **Menus:** `src/config/navigation.js` defines each role's menu. `ProtectedRoute` sends signed-out users to `/login` and users of another role away from a workspace (convenience only; the backend enforces access).
- **Services:** `student.js`, `advising.js`, `lecturer.js`, `admin.js`, `adminSystem.js`, `placement.js`, `reports.js`, `auth.js`, `http.js`. `http.js` adds the CSRF header and turns errors into friendly messages.
- **Pages by role:**
  - Student: Dashboard, Profile, Records, Courses, Progress, Advising, Workload, Study Plan, Predictions, Selection Guidance, Notifications.
  - Lecturer: Dashboard, Courses, Class Lists, Assessments, Results, Notifications.
  - Advisor: Dashboard, Advisees, Student Progress, Sessions, Recommendations, Workload, Predictions, Notifications.
  - Department head: Dashboard, Reports, Programmes and Courses, Monitoring.
  - Administrator: User Accounts, Roles, Structure (tabs), Configuration, Audit, Import.
  - Placement: Cycles, Field Catalogue, Engineering Options, Policy Versions, Evaluations, Decisions, Reports.
  - Public: landing page, login, forgot password, reset password.
- **Shared pieces:** `ResourceManager` (table plus add/edit/delete dialogs, used by structure and placement), `ReportTable` (filters, table, CSV export), `GpaChart` (solid line for official results, dashed for an estimate), `ui.jsx` (buttons, fields, dialogs, messages).
- **Official versus estimate:** estimates are drawn dashed and tagged "Estimate"; official results are solid.
- **Data hook:** `useAsync(load)` needs a stable `load` function (wrap it in `useCallback`) or it reloads forever.

## 9. Rules the code follows

- Permissions are checked by Django on every request and every record.
- Predictions are never written into official result tables, never shown as grades, and always carry model version and generation date.
- No secrets and no real student data in the repository. All sample data is fictional.
- Identifiers are UUIDs. Names and types follow the specification's data dictionary.
- All input is validated on the server. Error messages do not reveal internals. Passwords are salted hashes only.
- Important actions are written to the audit log.
- Academic rules the specification does not give are never inferred.

## 10. Unfinished features and known limits

### Not built

- **Prediction models and early warning (FR-37 to FR-48, FR-101 to FR-105).** No model is trained. The pages exist and show "no approved model yet". Missing: training pipeline, registering model versions, generating predictions, explanations (FR-42), early-warning notifications (FR-105), prediction requests by users (FR-37).
- **AI advising.** Advising is rule-based; there is no AI assistant.
- **Reports for four roles.** The **Reports** menu item for student, lecturer, advisor and administrator opens a "not built" placeholder (student progress report export FR-77, lecturer course summaries FR-78 and similar). Department head and placement reports are built.
- **Automatic eligibility.** Selection guidance compares choices and shows the policy, but cannot decide eligibility until the approved criteria are provided in a structured form.
- **Identifiable reports.** Department reports are aggregated only, because the documentation allows identifiable data only where institutionally authorized and does not define that rule.
- **Live university integration.** Data comes in through CSV import only, as the specification assumes.

### Limits of what is built

- **Not deployed.** Render, Vercel and Supabase setup is written but untried. A real email mailbox has not been tested; password-reset mail is only verified through the console and test backends.
- **No frontend automated tests.** Browser checks were run by hand during development; the scripts were not kept in the repository.
- **No accessibility audit** beyond sensible labels and keyboard-friendly dialogs.
- **Workload** is computed on request. The specification's stored workload table is not used.
- **Study planner** does not check study slots against the class timetable.
- **Study reminders** are created when the student opens Notifications. There is no background scheduler.
- **Settings default to unset.** Until an administrator sets the pass mark, workload limit and similar values, the UI says "not configured" and pass counts and concerns are not shown.
- **Free Render plan** sleeps when idle. **CSV imports** are parsed as text only, with no virus scan. **Backups** are Supabase's.
- **One academic period can be open at a time.** One placement cycle can be open at a time.

## 11. Design choices that are mine, not the specification's

These are defensible defaults. Change them if your supervisors say otherwise.

| Choice | Value | Where |
|---|---|---|
| Study reminder window | 2 days before a deadline | `accounts/notifications.py` |
| Study suggestion window | 14 days | `planning/scheduler.py` |
| Scheduling horizon | 8 weeks | `planning/scheduler.py` |
| Advisor recommendation types | course selection, repeated course, academic support, workload, other | `advising/` |
| Score ceiling | an assessment's weight | `lecturer/views.py` |
| Session lifetime | 12 hours | `SESSION_COOKIE_AGE` in settings |
| Login limit | 5 failures per 15 minutes per username | settings |
| Reset limit | 5 requests per hour per address; link valid 1 hour | settings |
| Import limits | 5000 rows or 2 MB | `academic/importer.py` |
| Evaluation outcome | always "needs review" | `placement/guidance.py` |

## 12. Adding the prediction models later

The specification gives requirements but no training procedure. It says targets and prediction points are fixed only after the authorized dataset and assessment calendar are examined.

What the specification fixes: two separate tasks (course-level risk or outcome, semester-level performance) with their own targets, versions and evaluation; a prediction time point from the real assessment calendar with nothing recorded afterwards used as input (FR-104); evaluation with precision, recall, F1 and a confusion matrix for categories, and mean absolute error and root mean squared error for numbers (FR-47); only approved models used; model version and date stored with every prediction; Computer Science only; early warnings advisory.

Suggested order once data is approved:

1. Get historical CS registrations, assessment scores, final results and the assessment calendar, with identifiers removed.
2. Load it with the existing CSV import (adapt the importer if the columns differ).
3. Profile the data and agree the targets, prediction point and allowed inputs with your supervisors.
4. Build a training script outside the website. Split by cohort or year, not at random. Compare simple baselines first. Compute the FR-47 metrics.
5. Register the trained model in `ModelVersion` with its training reference and evaluation summary, and approve it only after review.
6. Generate predictions into `PredictionRun` and `PredictionResult`. The student and advisor pages already read them. Then add early-warning notifications.

The amount of data decides the quality. With few past cohorts, say so in the evaluation instead of claiming accuracy.

## 13. Deployment

See `II/DEPLOYMENT.md` for the steps, the variables to enter in each dashboard and the security checklist. In short: Supabase for PostgreSQL (`DATABASE_URL` with `?sslmode=require`), Render for the API using `render.yaml` (each deploy runs `migrate` and `createcachetable`), Vercel for the site with `II/frontend/vercel.json` rewriting `/api` to the Render host so the browser sees one origin. Create the first administrator once with `python manage.py create_first_admin ...`. Do not run `seed_test_accounts` in production.

## 14. Troubleshooting

| Problem | Fix |
|---|---|
| `pip` says "No matching distribution found for Django" | Your Python is older than 3.10 or pip cannot reach PyPI. Check `python3 --version`; on Linux Mint 20 install a newer Python (for example with `uv`). |
| `python manage.py seed_test_accounts` refuses to run | It only runs with `DEBUG` on. Use the default dev settings, not production. |
| Pages say "needs the Django backend" | Set `VITE_USE_MOCK=false` in `II/frontend/.env.local` and restart `npm run dev`. |
| Login says too many attempts | Wait 15 minutes, or delete `db.sqlite3` and re-seed in development. |
| A page loads forever | A custom data hook was given an unstable function. Wrap the loader in `useCallback`. |
| Node errors on `npm install` | Use Node 20.19 or newer (`nvm install 22`). |
| Reset email not arriving locally | In development it prints in the backend terminal. |

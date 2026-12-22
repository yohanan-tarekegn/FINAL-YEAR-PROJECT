# Academic Intelligence front end

React + Vite front end for the AI-Powered Academic Intelligence & Student Performance Prediction System.

## Run it

Needs Node.js 20.19 or newer.

```
npm install
npm run dev
```

Open http://localhost:5173. The app starts in preview mode with fictional sample data, so no backend is needed.

| Figure | Page | How to reach it |
|---|---|---|
| 4.9 | Landing page | `/` |
| 4.10 | Student dashboard | Log in > Open student workspace |
| 4.11 | Administrator control panel | Log in > Open administrator workspace |

## Where things are

```
src/
  styles/tokens.css    colours, fonts, spacing: change the look here
  components/ui.jsx    Button, Panel, Tag, Field, Dialog, Message, Meter, ...
  layouts/AppShell.jsx sidebar and top bar shared by all six roles
  config/navigation.js menu of each role
  pages/               one folder per area
  services/            the only files that call the API
  mocks/               sample data, shaped like the data dictionary
```

## Add a page

1. Build it in `src/pages/...` from the parts in `components/ui.jsx`.
2. Add its path to `PAGES` in `src/App.jsx`. Its menu item already exists.
3. Add its requests to a file in `src/services`.

Until step 2 is done, the menu item opens a "not built yet" page.

## One design rule

Official results are solid. Estimates are always dashed: `<Panel estimate>`, `<Tag tone="estimate">`, and the dashed chart line. This keeps a prediction from looking like a grade.

## Connect Django

1. Set `VITE_USE_MOCK=false` in `.env`. Vite forwards `/api` to `http://localhost:8000`.
2. Create these endpoints, or change the paths in `src/services`. They are proposals; the mock files show the expected JSON.

| Method | Path | Used for |
|---|---|---|
| GET | `/api/v1/auth/csrf/` | sets the `csrftoken` cookie |
| POST | `/api/v1/auth/login/` | returns the user |
| POST | `/api/v1/auth/logout/` | ends the session |
| GET | `/api/v1/auth/me/` | current user, or 401/403 |
| GET | `/api/v1/students/me/dashboard/` | student dashboard |
| PATCH | `/api/v1/study-plan-items/:id/` | task status |
| GET | `/api/v1/admin/accounts/overview/` | accounts, recent actions, last import |
| POST | `/api/v1/admin/accounts/` | add an account |
| PATCH | `/api/v1/admin/accounts/:id/` | edit, suspend, or activate |

Django must check permissions on every request. The route guards here only choose what to show.

For Vercel, put your Render address in `vercel.json`.

## Administrator system pages (phase 5)

All need the Django backend (`VITE_USE_MOCK=false`); there is no preview data for them. Administrator role only.

- `GET /api/v1/admin/roles/` - read-only role overview with account counts
- `GET /api/v1/admin/configuration/`, `PATCH /api/v1/admin/configuration/<key>/` (`{value}`, `null` clears)
- `GET /api/v1/admin/audit/?action=&actor=&date_from=&date_to=&page=` - read-only
- `/api/v1/admin/structure/{departments,programmes,courses,periods,curricula,curriculum-courses,prerequisites,offerings}/` - list, create, `PATCH <id>/`, `DELETE <id>/`; `GET structure/instructors/`

## Data import (phase 6)

- `GET /api/v1/admin/imports/` - supported file kinds and their columns (`registrations`, `results`, `summaries`)
- `POST /api/v1/admin/imports/` `{kind, file_name, content, commit}` - CSV text. `commit: false` only checks the file. Returns `{total, accepted, rejected[{line, reason, student_number}], rejected_count, saved}`. Administrator only.

## Lecturer workspace (phase 7)

Lecturer role only; each lecturer sees only offerings assigned to them (others answer 404). Needs the Django backend.

- `GET /api/v1/lecturer/dashboard/`, `GET /api/v1/lecturer/courses/`, `GET /api/v1/lecturer/courses/<offering_id>/` (class list + assessments)
- `POST /api/v1/lecturer/courses/<offering_id>/assessments/`, `PATCH|DELETE /api/v1/lecturer/assessments/<id>/`
- `GET|PUT /api/v1/lecturer/assessments/<id>/scores/` (`{scores: [{registration_id, score}]}`; all-or-nothing)
- `GET /api/v1/lecturer/results/` - read-only final results of own courses

## Advising (phase 8, no AI)

- Student: `GET /api/v1/students/me/advising/` (advisor, recommendations, session dates; session notes are not shown), `POST /api/v1/students/me/advising/guidance/` `{topic}` (`outstanding|prerequisites|repeats|progress|other`). Rule-based, nothing stored; falls back to a referral to the advisor.
- Advisor (only students with a current assignment, others 404): `GET /api/v1/advisor/{dashboard,advisees,sessions,recommendations}/`, `GET advisees/<id>/progress/`, `POST sessions/`, `PATCH sessions/<id>/`, `POST recommendations/`
- Admin: `/api/v1/admin/structure/advisor-assignments/` (+ `choices/`); assignments are ended with a date, never deleted.

## Workload and notifications (phase 9)

- `GET /api/v1/students/me/workload/?period=<id>` and advisor `GET /api/v1/advisor/advisees/<id>/workload/` - credits, timetable overlaps, exam conflicts, deadlines, repeated courses, prerequisite issues, suggestions. A *concern* appears only when the matching setting is entered in System Configuration (`workload_max_credits`, `deadline_window_days`, `deadline_window_max`); otherwise the facts are shown with a note.
- `GET /api/v1/notifications/` (own only; also creates study-task reminders for eligible students), `POST /api/v1/notifications/<id>/read/`, `POST /api/v1/notifications/read-all/`
- Admin: `/api/v1/admin/structure/timetable-events/` (list, create, PATCH, DELETE)

## Study planner (phase 10)

CS students only (the departments set in System Configuration); others get `{eligible: false}` / 403.

- `GET /api/v1/students/me/study-plan/` - tasks, weekly availability, registered courses, suggested schedule, problems, overloaded periods, suggested tasks
- `POST /api/v1/students/me/study-plan/items/`, `PUT /api/v1/students/me/study-plan/availability/` (`{slots: [{day_of_week 1-7, start_time, end_time}]}`)
- `PATCH /api/v1/study-plan-items/:id/` - status (Figure 4.4 lifecycle) and/or `title, description, offering, due_date, estimated_minutes, planned_start, planned_end`; completed and cancelled tasks are final

## Predictions (phase 11, display only)

No model is built or trained. These endpoints only read stored results of completed runs of *approved* model versions; with none, `model_available` is false and the page says there is no approved model yet. No endpoint writes a prediction.

- `GET /api/v1/students/me/predictions/`, advisor `GET /api/v1/advisor/advisees/<id>/predictions/` (assigned advisees only)

## Selection guidance (phase 12)

Rule-based only. The data dictionary stores eligibility criteria as policy text, so the system does not decide eligibility. It refuses to evaluate (blocked, with reasons) unless the policy version is verified, has a source reference and is in effect, the cycle stage is open, a catalogue exists and the student has saved preferences. When it can evaluate, it records an advisory comparison with the policy version and the student's official results, and the outcome is "needs review". Official decisions are entered only by placement personnel and are shown apart from the advice.

Student (own data only; Stage Two needs a recorded Pre-Engineering selection, else 403):
- `GET /api/v1/students/me/selection/`, `PUT .../selection/preferences/` (`{stage, preferences:[{id, interest_notes}]}`, list order is the rank), `POST .../selection/evaluate/` (`{stage}`)

Placement personnel only (administrators have no route to these):
- `/api/v1/placement/{cycles,fields,engineering-options,policies,policy-versions,selections,decisions}/` (list, create, PATCH, DELETE where allowed), read-only `evaluations/` and `evaluations/<id>/`, `student-choices/`

## Reports and department head workspace (phase 13)

Reports are computed live from official records (no new tables) and contain counts and averages only. No individual student is named, because the documentation allows identifiable data only where institutionally authorized and that rule is not defined. Pass counts and "above the credit limit" counts appear only when the pass mark / credit limit is configured. Estimates are never mixed in. The department comes from the head's own staff record, not the request; another department's programme answers 404. Add `?export=csv` for a CSV (audited as `report_exported`; cells that start like formulas are neutralised).

- Head: `GET /api/v1/department/{dashboard,programmes,filters}/`, `GET /api/v1/department/reports/<registrations|programmes|workload|monitoring|prediction-evaluation>/?period=&programme=&course=`
- Placement: `GET /api/v1/placement/reports/<cycles|fields>/?cycle=`
- Not built: student, lecturer and advisor reports beyond the pages they already have, and administrator reports (no menu item in the documentation).

## Password reset and deployment (phase 14)

- `POST /api/v1/auth/password-reset/` `{email}` always answers 200 with the same text (429 after 5 requests an hour per address). `POST /api/v1/auth/password-reset/confirm/` `{uid, token, password}` (single use, 1 hour). Pages `/forgot-password` and `/reset-password`.
- Administrator: `POST /api/v1/admin/accounts/<id>/send-reset/` mails the account holder a link; the administrator never sees a password.
- Deployment steps, environment variables and the security checklist: `II/DEPLOYMENT.md`, `render.yaml`, `II/frontend/vercel.json`.

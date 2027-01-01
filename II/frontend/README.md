# Academic Intelligence front end

React + Vite front end for the AI-Powered Academic Intelligence & Student Performance Prediction System (documentation version 6).

## Run it

Needs Node.js 20.19 or newer.

```
npm install
npm run dev
```

Open http://localhost:5173. The app starts in preview mode (`VITE_USE_MOCK=true`) with fictional sample data. Only the student pages that have sample data work in preview; the registrar, department head and lecturer pages need the Django backend.

To use the backend: start it first (see `../backend/README.md`), then run `VITE_USE_MOCK=false npm run dev`, or set `VITE_USE_MOCK=false` in `.env` (see `.env.example`). Vite forwards `/api` to `http://localhost:8000`. Sign in with the fictional accounts the backend's `seed_test_accounts` command creates, for example `selam.b@example.test`.

## Where things are

```
src/
  styles/tokens.css    colours, fonts, spacing: change the look here
  components/ui.jsx    Button, Panel, Tag, Field, Dialog, Message, Meter, ...
  layouts/AppShell.jsx sidebar and top bar shared by all four roles
  config/navigation.js menu of each role (Student, Registrar, Lecturer, Department head)
  pages/               one folder per role: student, registrar, lecturer, department, auth, landing
  services/            the only files that call the API
  mocks/               sample data for preview mode
```

## Add a page

1. Build it in `src/pages/...` from the parts in `components/ui.jsx`.
2. Add its path to `PAGES` in `src/App.jsx`. Its menu item already exists.
3. Add its requests to a file in `src/services`.

Until step 2 is done, the menu item opens a "not built yet" page. Hiding a menu item is never authorization: Django checks every request.

## Design rules

- Everything a student enters is labelled "student-reported". There are no official records in this system.
- Estimates are always dashed: `<Panel estimate>`, `<Tag tone="estimate">`, and the dashed chart line. Entered results are solid. This keeps a prediction from looking like a grade.
- Sample data carries a "Sample data" label.
- External factors have no free text. A lecturer sees an unshared factor only as "private reason".

## API (all under `/api/v1/`)

Anonymous callers get 401, the wrong role gets 403, a record that is not yours or not in the sections listed under your name gets 404.

| Area | Endpoints |
|---|---|
| Auth | `auth/{csrf,login,logout,me,register,registration-notice,verify-email,resend-verification,password-reset,password-reset/confirm}/` |
| Student | `students/me/{dashboard,profile,programme,academic-data,courses,semester-results,external-factors,progress,progress/download,workload,study-plan,study-plan/items,study-plan/availability,advice,predictions,history,selection}/` (and `.../<id>/` for edit and delete of own entries), `study-plan-items/<id>/` |
| Selection advice | `students/me/selection/` (+ `requests/`, `requests/<id>/`, `requests/<id>/submit/`) |
| Notifications (student only) | `notifications/`, `notifications/read-all/`, `notifications/<id>/read/` |
| Registrar | `registrar/periods/` (+ `<id>/`, `publish`, `close`, `events`, `upload`), `registrar/events/<id>/`, `registrar/schedule-template/`, `registrar/entry-points/` (+ `<id>/`, `upload/`), `registrar/entry-points-template/` |
| Department head | `department/{programmes,curricula,courses}/` (+ publish, retire, upload, prerequisites; each curriculum course has a difficulty label), `department/curriculum-template/` |
| Lecturer | `lecturer/{courses,students,history}/` (history filters: `course`, `section`, `student`, `risk`) |

Prediction and advice requests that need the prediction service answer with a clear message and no number while there is no approved model or the service is stopped.

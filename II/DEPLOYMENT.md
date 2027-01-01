# Deployment: Supabase, Render, Vercel

Nothing here is secret. Values in `<angle brackets>` are entered in each host's dashboard, never committed.

## 1. Database (Supabase PostgreSQL)
1. Create a project and copy the connection string (Settings, Database). Use the pooled or direct string and keep `?sslmode=require` so the connection uses TLS.
2. Keep it only as the `DATABASE_URL` environment variable on Render.

## 2. API (Render)
1. New, Blueprint, pick this repository. `render.yaml` at the repository root creates the service (root `II/backend`).
2. Fill the variables marked `sync: false`: `DATABASE_URL`, `DJANGO_ALLOWED_HOSTS` (the Render host name), `DJANGO_CSRF_TRUSTED_ORIGINS` and `FRONTEND_URL` (your Vercel origin, `https://...`), and the email settings below. `DJANGO_SECRET_KEY` is generated for you.
3. Every deploy runs `migrate` and `createcachetable`. The cache table keeps login and password-reset rate limits shared by all workers and across restarts.
4. Staff accounts are created at setup, in the Render shell (students register themselves on the website). The command asks for the password at a hidden prompt:
   `python manage.py setup_academic_structure` (once: creates the CS, IT and IS departments; programme names are entered by each department head).
   `python manage.py load_selection_options <file.csv>` (the fields and Pre-Engineering departments with their criteria, from published university sources; columns: stage,name,description,source_note,criterion_type,criterion_value,minimum_score,weight).
   `python manage.py create_staff --role registrar --email <address> --full-name "<full name>"`
   `python manage.py create_staff --role head --department CS --email <address> --full-name "<full name>"` (the department must already exist; roles are `registrar`, `lecturer`, `head`).
   Academic rules (pass mark, credit limit, deadline-crowding rule): set the environment variables `MINIMUM_PASS_GRADE_POINTS`, `WORKLOAD_MAX_CREDITS`, `DEADLINE_WINDOW_DAYS`, `DEADLINE_WINDOW_MAX`, `WORKLOAD_MIN_CREDITS` and `DIFFICULT_COURSES_MAX` on Render once the university gives them. Until then the website says "not configured".
   Do not run `seed_test_accounts` there: it refuses unless `DEBUG` is on, and it only makes fictional accounts.
5. Email: verification links (student registration) and password-reset links are sent with SMTP (`EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `DEFAULT_FROM_EMAIL`). Production refuses to start without `EMAIL_HOST`. Use an address your university controls.

## 3. Website (Vercel)
1. Import the repository, root directory `II/frontend`, framework Vite. Set `VITE_USE_MOCK=false`.
2. Edit `II/frontend/vercel.json`: replace `YOUR-API-HOST.onrender.com` with the Render host. The `/api` rewrite makes the browser talk to one origin, so the Lax session cookie and the CSRF cookie work without cross-site cookie settings.

## 4. After deploying
- Open `/login` and sign in as the registrar or a department head.
- Optional: set `ALLOWED_REGISTRATION_EMAIL_DOMAINS` to restrict student registration to university addresses.
- Test registration with email verification and a password reset end to end with a real mailbox.

## Security checklist
- `python manage.py check --deploy` with production settings reports only the optional HSTS-preload notice.
- Session and CSRF cookies are Secure and HttpOnly (CSRF cookie readable by the page by design); sessions end after 12 hours (`SESSION_COOKIE_AGE_SECONDS`).
- HTTPS redirect and HSTS are on; the app sends `X-Frame-Options: DENY`, `nosniff` and a same-origin referrer policy.
- Every API route rejects anonymous callers (an automated test walks all routes). Role and department checks are enforced in the backend per request.
- Logins are rate-limited per email address (5 failures in 15 minutes); password-reset requests per email (5 an hour). Both are stored in the database cache.
- Password reset uses Django's time-limited, single-use tokens (1 hour). Requests always answer the same, so addresses cannot be discovered.
- Passwords are salted hashes. Audit entries hold no passwords or tokens. No secrets are in the repository.
- Known limits: the free Render plan sleeps when idle; backups are Supabase's.

## Prediction service

The prediction service (`II/prediction_service`) is a separate small FastAPI app, deployed on its own (for example a second Render web service with `pip install -r requirements.txt` and `uvicorn app.main:app --host 0.0.0.0 --port $PORT`). Set the same long random `PREDICTION_SERVICE_KEY` on it and on the backend, and `PREDICTION_SERVICE_URL` on the backend. Do not set `PREDICTION_ENABLE_SAMPLE_STUB` in production. There is no trained model yet: until one is trained, evaluated, approved (a `ModelVersion` row with `is_approved`) and loaded in the service, students see "no approved prediction model yet". If the service is stopped, prediction requests fail with a clear message and the rest of the system works.

## Upgrading from the earlier (v5) release
The v6 migrations reshape tables and carry data over; they never need a manual step. The old `advising` and `placement` apps were removed from the code after their migrations had dropped their tables. Deploy the previous release first so those migrations run, then this one. A database that skipped them keeps the old tables unused; nothing reads them. The `SystemConfiguration` table is dropped by `accounts` migration 0007, which stops and lists any stored value that the environment variables do not yet hold, so set those variables first. Staff notifications from the old release are removed by `accounts` migration 0006 (notifications are student-only in v6).

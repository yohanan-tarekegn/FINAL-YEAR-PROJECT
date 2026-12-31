# Running the whole system locally

Two servers: the Django API (port 8000) and the React website (port 5173). Open two terminals.

**Terminal 1, backend** (Python 3.13; details in `backend/README.md`)

```bash
cd II/backend
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py setup_academic_structure
.venv/bin/python manage.py seed_test_accounts --password <a-dev-only-password>
.venv/bin/python manage.py runserver
```

**Terminal 2, frontend** (Node 20.19 or newer; details in `frontend/README.md`)

```bash
cd II/frontend
npm install
VITE_USE_MOCK=false npm run dev
```

Open http://localhost:5173 and sign in with `selam.b@example.test` (student), `mulu.t@example.test` (lecturer), `abel.k@example.test` (department head) or `rahel.m@example.test` (registrar), using the password you chose.

Without the backend, `npm run dev` alone starts the site in preview mode with sample data (student pages only).

| Folder | Content |
|---|---|
| `backend/` | Django API, with its own README |
| `frontend/` | React website, with its own README |
| `prediction_service/` | separate prediction service (optional, no trained model yet) |
| `DEPLOYMENT.md` | Supabase, Render and Vercel |

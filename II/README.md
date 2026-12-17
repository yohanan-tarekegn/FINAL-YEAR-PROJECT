# Academic Intelligence Web Prototype

This folder contains the React/Vite interface prototype for Chapter 4 of the **AI-Powered Academic Intelligence & Student Performance Prediction System**.

The prototype establishes the visual system and reusable page structure intended to carry forward into implementation. It includes the Hawassa University logo, a public landing page, student workspace, administrator workspace, and module-level interface views.

## Included interface areas

### Public
- University-branded landing page
- Platform overview and entry into the prototype

### Student
- Overview dashboard
- Academic records
- Separate course-level and semester-level performance insight panels
- Workload overview
- Editable in-session study-plan draft
- Advising information
- Two-stage selection guidance explanation

### Administrator
- Overview dashboard
- User and role management design area
- Academic structure design area
- Placement policy management design area
- Reports, audit logs, and settings design areas

The role selector is a **preview control**, not authentication. The navigation and study-plan interactions are local demonstrations only. Other module screens intentionally show unavailable states until approved data, policies, and backend services are connected.

## Technology

- React
- Vite
- JavaScript
- CSS
- Hawassa University logo asset: `src/logo.jpeg`

No backend, database connection, live authentication, Docker, or container runtime is included at this stage. All displayed states are illustrative interface content and must not be interpreted as real Hawassa University data.

## Run locally

Requires Node.js and npm.

```bash
cd II
npm install
npm run dev
```

To create a production frontend build:

```bash
npm run build
npm run preview
```

## Planned application architecture

The prototype is intended to evolve into the agreed project stack:

- React frontend
- Django and Django REST Framework backend
- Supabase managed PostgreSQL database
- Planned frontend hosting: Vercel
- Planned backend hosting: Render

These services are not connected in this prototype. The React page structure and reusable interface elements are intended to remain the presentation foundation; implementation will add API integration, authentication, validation, data loading, and protected workflows.

## Image placeholder

The landing page uses the official university logo and retains a clearly labelled campus-image placeholder. An approved campus or student-learning image can be supplied later without changing the overall page structure.

## Important scope notes

- The student and administrator views are interface demonstrations only.
- The prototype does not store, process, or retrieve personal student records.
- GPA, user counts, prediction outputs, placement decisions, and policy data are not fabricated; unavailable information is explicitly identified.
- Stage One selection guidance is university-wide for eligible students. Stage Two applies only to eligible students recorded as having selected Pre-Engineering, where a specific Engineering programme selection is required.
- The prototype is a design foundation, not a claim that all planned modules are implemented.

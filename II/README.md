# Academic Intelligence Web Prototype

This folder contains a small React/Vite interface prototype for Chapter 4 of the **AI-Powered Academic Intelligence & Student Performance Prediction System**.

It is deliberately a presentation prototype, not the production application. The purpose is to establish the basic frontend structure and demonstrate the proposed visual layouts before the implementation phase.

## Current prototype screens

- Public landing page
- Student workspace dashboard
- Administrator workspace dashboard
- Navigation placeholders for academic records, performance, workload, study planning, advising, selection guidance, users and roles, academic structure, placement policies, reports, audit logs, and settings

The landing page includes a clearly marked optional image placeholder. No external image assets are required to run the prototype.

## Technology

- React
- Vite
- JavaScript
- CSS

No backend, database connection, authentication service, Docker, or container runtime is included at this stage. All displayed values are illustrative placeholders and must not be interpreted as real Hawassa University data.

## Run locally

Requires Node.js and npm.

\`\`\`bash
cd II
npm install
npm run dev
\`\`\`

To create a production frontend build:

\`\`\`bash
npm run build
npm run preview
\`\`\`

## Planned application architecture

The prototype is intended to evolve into the agreed project stack:

- React frontend
- Django and Django REST Framework backend
- Supabase managed PostgreSQL database
- Planned frontend hosting: Vercel
- Planned backend hosting: Render

These services are not connected in this prototype.

## Image placeholder

The landing page currently uses a CSS placeholder in place of a campus or student-learning image. An approved image can be added during the visual refinement stage without changing the page structure.

## Important scope notes

- The student and administrator views are interface demonstrations only.
- The prototype does not store, process, or retrieve personal student records.
- Prediction values, GPA, user counts, placement decisions, and policy data are not fabricated; unavailable values are explicitly shown as unavailable.
- The two-stage selection guidance is represented in the navigation and explanatory copy: Stage One is university-wide; Stage Two is only for eligible students recorded as having selected Pre-Engineering.
- The prototype is a starting point for the later implementation, not a commitment that every placeholder module is already functional.

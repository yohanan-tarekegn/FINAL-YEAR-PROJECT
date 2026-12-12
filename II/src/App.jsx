import { useState } from "react";

const navItems = [
  ["Overview", "⌂"],
  ["Academic Records", "▤"],
  ["Performance", "↗"],
  ["Workload", "◷"],
  ["Study Plan", "✓"],
  ["Advising", "◉"],
  ["Selection Guidance", "◇"]
];

function Brand({ light = false }) {
  return <div className={"brand" + (light ? " brand-light" : "")}>
    <span className="brand-mark">H</span>
    <span><strong>Hawassa</strong><small>ACADEMIC INTELLIGENCE</small></span>
  </div>;
}

function Pill({ children, tone = "blue" }) {
  return <span className={"pill pill-" + tone}>{children}</span>;
}

function Landing({ onEnter }) {
  return <main className="landing">
    <header className="site-header wrap">
      <Brand />
      <nav className="landing-nav"><a href="#features">Platform</a><a href="#how">How it works</a><a href="#about">About</a></nav>
      <button className="button button-dark" onClick={onEnter}>Open prototype <span>↗</span></button>
    </header>
    <section className="hero wrap">
      <div className="hero-copy">
        <Pill tone="teal">STUDENT-CENTRED ACADEMIC SUPPORT</Pill>
        <h1>Make informed decisions about your <em>academic journey.</em></h1>
        <p className="hero-lead">A unified academic intelligence platform designed to help students understand their progress, plan their workload, and access timely academic guidance.</p>
        <div className="hero-actions"><button className="button button-primary" onClick={onEnter}>Explore the platform <span>→</span></button><a className="text-link" href="#features">Discover the features ↓</a></div>
        <div className="hero-proof"><span className="proof-dot"></span><span>Academic records · Performance insights · Guided planning</span></div>
      </div>
      <div className="hero-art">
        <div className="hero-art-glow"></div>
        <div className="image-placeholder">
          <div className="placeholder-icon">▧</div>
          <strong>IMAGE PLACEHOLDER</strong>
          <span>Optional campus or student-learning image</span>
          <small>Add an approved image here later</small>
        </div>
        <div className="floating-note note-top"><span className="note-icon">↗</span><span><b>Academic progress</b><small>Clear, timely insights</small></span></div>
        <div className="floating-note note-bottom"><span className="note-icon note-teal">✓</span><span><b>Personal study plan</b><small>Built around your goals</small></span></div>
      </div>
    </section>
    <section className="feature-strip" id="features"><div className="wrap feature-grid">
      <div><span className="feature-icon">▤</span><b>Academic overview</b><p>Keep academic information in one place.</p></div>
      <div><span className="feature-icon">⌁</span><b>Performance insights</b><p>Understand estimates separately from official results.</p></div>
      <div><span className="feature-icon">◷</span><b>Workload planning</b><p>Review course load and organize study activities.</p></div>
      <div><span className="feature-icon">◇</span><b>Selection guidance</b><p>Explore approved options and policy-based guidance.</p></div>
    </div></section>
    <section className="how-section wrap" id="how"><div><Pill tone="blue">A CLEARER WAY FORWARD</Pill><h2>One platform.<br/><em>Better academic visibility.</em></h2></div><p>Designed around the academic journey: access verified records, review progress, understand available support, and make use of guidance that is clearly explained and appropriately scoped.</p></section>
    <footer className="site-footer wrap"><Brand /><span>Academic Intelligence prototype · Hawassa University</span></footer>
  </main>;
}

function Sidebar({ active, setActive, role, setRole, onHome }) {
  return <aside className="sidebar">
    <div className="sidebar-brand"><Brand light /></div>
    <div className="workspace-label">WORKSPACE</div>
    <div className="side-nav">
      {(role === "Student" ? navItems : [["Overview","⌂"],["Users & Roles","♙"],["Academic Structure","▦"],["Placement Policies","◇"],["Reports","▤"],["Audit Logs","◷"],["Settings","⚙"]]).map(([label, icon]) =>
        <button key={label} className={"side-link" + (active === label ? " active" : "")} onClick={() => setActive(label)}><span>{icon}</span>{label}{label === "Selection Guidance" && <i>NEW</i>}</button>
      )}
    </div>
    <div className="sidebar-bottom">
      <div className="help-card"><span>?</span><b>Need assistance?</b><small>Contact your academic support office.</small></div>
      <button className="side-link side-home" onClick={onHome}><span>↩</span>Back to landing page</button>
    </div>
  </aside>;
}

function Topbar({ role, setRole }) {
  return <header className="topbar">
    <div><span className="breadcrumb">Workspace</span><span className="crumb-sep">/</span><b>{role} portal</b></div>
    <div className="topbar-actions"><span className="period-label">2026/27 · Semester I</span><button className="icon-button" aria-label="Notifications">♧<i></i></button><div className="user-chip"><span className="avatar">{role === "Student" ? "ST" : "AD"}</span><span><b>{role === "Student" ? "Student User" : "System Admin"}</b><small>{role}</small></span></div><select aria-label="Preview role" value={role} onChange={e => setRole(e.target.value)}><option>Student</option><option>Administrator</option></select></div>
  </header>;
}

function StatCard({ label, value, note, icon, tone }) {
  return <article className="stat-card"><div className={"stat-icon " + tone}>{icon}</div><span className="stat-label">{label}</span><strong className="stat-value">{value}</strong><small>{note}</small></article>;
}

function StudentOverview() {
  return <>
    <div className="page-heading"><div><Pill tone="teal">STUDENT OVERVIEW</Pill><h1>Good morning, Student.</h1><p>Here is a snapshot of your academic journey this semester.</p></div><button className="button button-outline">Download summary ↓</button></div>
    <div className="stats-grid">
      <StatCard label="Cumulative GPA" value="— —" note="Official result not connected" icon="◈" tone="stat-blue"/>
      <StatCard label="Completed credits" value="—" note="Based on verified records" icon="▤" tone="stat-teal"/>
      <StatCard label="Current courses" value="—" note="Registration data required" icon="▦" tone="stat-violet"/>
      <StatCard label="Study plan" value="Not set" note="Create your semester plan" icon="✓" tone="stat-amber"/>
    </div>
    <div className="dashboard-grid">
      <section className="panel progress-panel"><div className="panel-heading"><div><h2>Academic progress</h2><p>Your progress will appear when official records are available.</p></div><Pill>RECORD-BASED</Pill></div><div className="empty-chart"><div className="chart-placeholder"><span>▥</span><b>Progress visualization</b><small>Awaiting verified curriculum and academic records</small></div></div><div className="legend"><span><i className="legend-blue"></i>Completed</span><span><i className="legend-grey"></i>Remaining</span></div></section>
      <section className="panel tasks-panel"><div className="panel-heading"><div><h2>Next steps</h2><p>Suggested actions to get started.</p></div></div><div className="task-list"><div className="task-row"><span className="task-number">01</span><span><b>Review your academic profile</b><small>Check your programme and personal details.</small></span><span className="task-arrow">→</span></div><div className="task-row"><span className="task-number">02</span><span><b>Explore your academic records</b><small>View verified course and result information.</small></span><span className="task-arrow">→</span></div><div className="task-row"><span className="task-number">03</span><span><b>Create a study plan</b><small>Organize your semester activities.</small></span><span className="task-arrow">→</span></div></div></section>
    </div>
    <div className="notice-banner"><span>ⓘ</span><div><b>Prototype data notice</b><p>This interface is a design prototype. No student records, grades, predictions, or official university decisions are connected.</p></div></div>
  </>;
}

function AdminOverview() {
  return <>
    <div className="page-heading"><div><Pill tone="violet">ADMINISTRATION</Pill><h1>System overview</h1><p>Monitor platform configuration and the readiness of core academic services.</p></div><button className="button button-primary">System settings ↗</button></div>
    <div className="stats-grid">
      <StatCard label="User accounts" value="—" note="No live user directory connected" icon="♙" tone="stat-blue"/>
      <StatCard label="Academic departments" value="3" note="CS · IT · IS (planned scope)" icon="▦" tone="stat-teal"/>
      <StatCard label="Active placement cycles" value="—" note="Requires approved cycle data" icon="◇" tone="stat-violet"/>
      <StatCard label="System alerts" value="0" note="Prototype demonstration only" icon="♧" tone="stat-amber"/>
    </div>
    <div className="dashboard-grid admin-grid">
      <section className="panel"><div className="panel-heading"><div><h2>Platform modules</h2><p>Planned service areas and implementation status.</p></div></div><div className="module-list"><div><span className="module-dot dot-ready"></span><b>Identity and access</b><Pill tone="teal">DESIGN</Pill></div><div><span className="module-dot dot-ready"></span><b>Academic structure</b><Pill tone="teal">DESIGN</Pill></div><div><span className="module-dot dot-pending"></span><b>Academic intelligence</b><Pill tone="amber">DATA REQUIRED</Pill></div><div><span className="module-dot dot-pending"></span><b>Selection policy management</b><Pill tone="amber">POLICY REQUIRED</Pill></div><div><span className="module-dot dot-ready"></span><b>Reporting and audit</b><Pill tone="teal">DESIGN</Pill></div></div></section>
      <section className="panel"><div className="panel-heading"><div><h2>Administrative checklist</h2><p>Items to configure before deployment.</p></div></div><div className="check-list"><p><span>○</span> Confirm approved user roles and permissions</p><p><span>○</span> Import verified academic structure</p><p><span>○</span> Configure approved placement policies</p><p><span>○</span> Confirm data access and retention rules</p><p><span>○</span> Configure production environment secrets</p></div></section>
    </div>
    <div className="notice-banner"><span>ⓘ</span><div><b>Administrative scope</b><p>Technical administration is separate from authority to alter academic results or make official student-placement decisions.</p></div></div>
  </>;
}

function PlaceholderPage({ title, description }) {
  return <section className="panel placeholder-page"><div className="placeholder-page-icon">◫</div><h2>{title}</h2><p>{description}</p><Pill tone="amber">DESIGN PLACEHOLDER</Pill><small>This section will be implemented in the development phase after its data and workflow requirements are confirmed.</small></section>;
}

function Workspace({ onHome }) {
  const [role, setRole] = useState("Student");
  const [active, setActive] = useState("Overview");
  const admin = role === "Administrator";
  const page = active === "Overview" ? (admin ? <AdminOverview/> : <StudentOverview/>) :
    <PlaceholderPage title={active} description={active === "Selection Guidance" ? "University-wide field guidance, with a separate Pre-Engineering-only Engineering programme stage." : "A planned module in the academic intelligence platform."}/>;
  return <div className="app-shell"><Sidebar active={active} setActive={setActive} role={role} setRole={setRole} onHome={onHome}/><main className="main-area"><Topbar role={role} setRole={v => {setRole(v);setActive("Overview");}}/><div className="page-content">{page}<footer className="workspace-footer"><span>Hawassa University · Academic Intelligence</span><span>Prototype interface · Not connected to live university systems</span></footer></div></main></div>;
}

export default function App() {
  const [workspace, setWorkspace] = useState(false);
  return workspace ? <Workspace onHome={() => setWorkspace(false)}/> : <Landing onEnter={() => setWorkspace(true)}/>;
}
import { useMemo, useState } from "react";
import universityLogo from "./logo.jpeg";

const studentNav = [
  ["Overview", "⌂"], ["Academic Records", "▤"], ["Performance", "↗"],
  ["Workload", "◷"], ["Study Plan", "✓"], ["Advising", "◉"],
  ["Selection Guidance", "◇"]
];
const adminNav = [
  ["Overview", "⌂"], ["Users & Roles", "♙"], ["Academic Structure", "▦"],
  ["Placement Policies", "◇"], ["Reports", "▤"], ["Audit Logs", "◷"], ["Settings", "⚙"]
];

function Brand({ light = false, compact = false }) {
  return <div className={`brand ${light ? "brand-light" : ""} ${compact ? "brand-compact" : ""}`}>
    <img className="brand-logo" src={universityLogo} alt="Hawassa University logo" />
    <span className="brand-copy"><strong>Hawassa University</strong><small>ACADEMIC INTELLIGENCE</small></span>
  </div>;
}
function Pill({ children, tone = "blue" }) { return <span className={`pill pill-${tone}`}>{children}</span>; }
function Button({ children, variant = "primary", ...props }) { return <button className={`button button-${variant}`} {...props}>{children}</button>; }

function Landing({ onEnter }) {
  return <main className="landing">
    <header className="site-header wrap">
      <Brand />
      <nav className="landing-nav" aria-label="Main navigation">
        <a href="#platform">Platform</a><a href="#approach">Our approach</a><a href="#institution">Institution</a>
      </nav>
      <Button variant="dark" onClick={onEnter}>Explore prototype <span>↗</span></Button>
    </header>
    <section className="hero wrap">
      <div className="hero-copy">
        <Pill tone="teal">STUDENT-CENTRED ACADEMIC SUPPORT</Pill>
        <h1>See your progress.<br/><em>Shape your next step.</em></h1>
        <p className="hero-lead">An academic intelligence platform concept for helping students understand their academic progress, plan their workload, and access timely, explainable guidance.</p>
        <div className="hero-actions"><Button onClick={onEnter}>Explore the platform <span>→</span></Button><a className="text-link" href="#platform">Discover the platform ↓</a></div>
        <div className="hero-proof"><span className="proof-dot"></span><span>Academic records · Performance insights · Guided planning</span></div>
      </div>
      <div className="hero-art" aria-label="Illustrative academic support graphic">
        <div className="hero-art-glow"></div>
        <div className="campus-placeholder">
          <div className="campus-placeholder-mark"><img src={universityLogo} alt="" /></div>
          <strong>HAWASSA UNIVERSITY</strong>
          <span>Academic intelligence for informed decisions</span>
          <small>Campus image can be added here later</small>
        </div>
        <div className="floating-note note-top"><span className="note-icon">↗</span><span><b>Academic progress</b><small>Clear, timely insights</small></span></div>
        <div className="floating-note note-bottom"><span className="note-icon note-teal">✓</span><span><b>Personal study plan</b><small>Built around your goals</small></span></div>
      </div>
    </section>
    <section className="feature-strip" id="platform"><div className="wrap feature-grid">
      <div><span className="feature-icon">▤</span><b>Academic overview</b><p>Understand your academic information in one place.</p></div>
      <div><span className="feature-icon">⌁</span><b>Performance insights</b><p>Distinguish official results from analytical estimates.</p></div>
      <div><span className="feature-icon">◷</span><b>Workload planning</b><p>Review course load and organize study activities.</p></div>
      <div><span className="feature-icon">◇</span><b>Selection guidance</b><p>Explore options using approved criteria and policies.</p></div>
    </div></section>
    <section className="how-section wrap" id="approach">
      <div><Pill tone="blue">A CLEARER WAY FORWARD</Pill><h2>One platform.<br/><em>Better academic visibility.</em></h2></div>
      <p>The proposed platform brings academic information and student support into a coordinated experience. It is designed to explain its outputs, respect approved university policies, and keep advisory guidance separate from official academic decisions.</p>
    </section>
    <section className="institution-band" id="institution"><div className="wrap institution-inner"><Brand/><div><b>Hawassa University · Institute of Technology</b><span>School of Informatics · Interface design prototype</span></div></div></section>
    <footer className="site-footer wrap"><span>Academic Intelligence & Student Performance Prediction System</span><span>Prototype only · Not connected to university systems</span></footer>
  </main>;
}

function Sidebar({ active, setActive, role, onHome }) {
  const items = role === "Student" ? studentNav : adminNav;
  return <aside className="sidebar">
    <div className="sidebar-brand"><Brand light /></div>
    <div className="workspace-label">{role.toUpperCase()} WORKSPACE</div>
    <nav className="side-nav" aria-label={`${role} navigation`}>
      {items.map(([label, icon]) => <button key={label} className={`side-link ${active === label ? "active" : ""}`} onClick={() => setActive(label)} aria-current={active === label ? "page" : undefined}>
        <span className="side-icon">{icon}</span>{label}{label === "Selection Guidance" && <i>ELIGIBILITY</i>}
      </button>)}
    </nav>
    <div className="sidebar-bottom">
      <div className="help-card"><span>?</span><b>Need assistance?</b><small>Contact the appropriate academic support office.</small></div>
      <button className="side-link side-home" onClick={onHome}><span>↩</span>Back to landing page</button>
    </div>
  </aside>;
}

function Topbar({ role, setRole, active }) {
  const [notificationsOpen, setNotificationsOpen] = useState(false);
  return <header className="topbar">
    <div className="topbar-crumb"><span className="breadcrumb">Workspace</span><span className="crumb-sep">/</span><b>{active}</b></div>
    <div className="topbar-actions">
      <span className="period-label">Academic period · To be configured</span>
      <div className="notification-wrap">
        <button className="icon-button" aria-label="Show notifications" aria-expanded={notificationsOpen} onClick={() => setNotificationsOpen(v => !v)}>♧<i></i></button>
        {notificationsOpen && <div className="notification-popover"><b>Notifications</b><p>No live notifications are available in this prototype.</p><small>Notifications will be provided by the connected application.</small></div>}
      </div>
      <div className="user-chip"><span className="avatar">{role === "Student" ? "ST" : "AD"}</span><span><b>{role === "Student" ? "Student preview" : "Administrator preview"}</b><small>{role} · Demo view</small></span></div>
      <label className="role-preview"><span>Preview as</span><select aria-label="Preview role" value={role} onChange={e => setRole(e.target.value)}><option>Student</option><option>Administrator</option></select></label>
    </div>
  </header>;
}

function PageHeading({ eyebrow, title, description, action }) {
  return <div className="page-heading"><div>{eyebrow && <Pill tone="blue">{eyebrow}</Pill>}<h1>{title}</h1><p>{description}</p></div>{action}</div>;
}
function StatCard({ label, value, note, icon, tone = "stat-blue" }) {
  return <article className="stat-card"><div className={`stat-icon ${tone}`}>{icon}</div><span className="stat-label">{label}</span><strong className="stat-value">{value}</strong><small>{note}</small></article>;
}
function Notice({ title = "Prototype data notice", children, tone = "info" }) {
  return <div className={`notice-banner notice-${tone}`}><span>{tone === "warning" ? "!" : "ⓘ"}</span><div><b>{title}</b><p>{children}</p></div></div>;
}
function Panel({ title, description, action, children, className = "" }) {
  return <section className={`panel ${className}`}><div className="panel-heading"><div><h2>{title}</h2>{description && <p>{description}</p>}</div>{action}</div>{children}</section>;
}
function EmptyState({ icon = "▤", title, children }) {
  return <div className="empty-state"><span>{icon}</span><b>{title}</b><p>{children}</p></div>;
}
function TableEmpty({ columns, message }) {
  return <div className="table-empty" style={{ gridTemplateColumns: `repeat(${columns}, minmax(0, 1fr))` }}><span>{message}</span></div>;
}

function StudentOverview({ navigate }) {
  return <>
    <PageHeading eyebrow="STUDENT OVERVIEW" title="Your academic journey" description="A clear starting point for reviewing your academic information and planning ahead." action={<Pill tone="teal">STUDENT VIEW</Pill>}/>
    <div className="stats-grid">
      <StatCard label="Cumulative GPA" value="Not available" note="Requires verified academic records" icon="◈"/>
      <StatCard label="Completed credits" value="Not available" note="Requires approved curriculum data" icon="▤" tone="stat-teal"/>
      <StatCard label="Current courses" value="Not available" note="Registration data not connected" icon="▦" tone="stat-violet"/>
      <StatCard label="Study plan" value="Not created" note="You can draft a personal plan" icon="✓" tone="stat-amber"/>
    </div>
    <div className="dashboard-grid">
      <Panel title="Academic progress" description="Your progress will appear when verified records are connected.">
        <EmptyState icon="▥" title="Progress overview is not available yet">The system needs your approved curriculum, course registrations, and official results before it can calculate progress.</EmptyState>
      </Panel>
      <Panel title="Suggested next steps" description="Explore the main student services.">
        <div className="action-list">
          {[
            ["01","Review academic records","View verified course and result information.","Academic Records"],
            ["02","Understand performance insights","See supported course and semester-level outputs.","Performance"],
            ["03","Create a study plan","Organize your semester activities.","Study Plan"]
          ].map(([n,t,d,p]) => <button className="action-row" key={n} onClick={() => navigate(p)}><span className="action-number">{n}</span><span><b>{t}</b><small>{d}</small></span><span className="action-arrow">→</span></button>)}
        </div>
      </Panel>
    </div>
    <Notice>All displayed values are intentionally unavailable. This prototype is not connected to student records, grades, predictions, or official university decisions.</Notice>
  </>;
}

function AdminOverview({ navigate }) {
  return <>
    <PageHeading eyebrow="SYSTEM ADMINISTRATION" title="Platform overview" description="Review configuration areas and the readiness of the planned academic services." action={<Pill tone="violet">ADMIN VIEW</Pill>}/>
    <div className="stats-grid">
      <StatCard label="User accounts" value="Not connected" note="No live user directory" icon="♙"/>
      <StatCard label="Academic departments" value="3 in scope" note="CS · IT · IS" icon="▦" tone="stat-teal"/>
      <StatCard label="Placement cycles" value="Not configured" note="Requires approved cycle data" icon="◇" tone="stat-violet"/>
      <StatCard label="Model registry" value="Not connected" note="No deployed model is available" icon="⌁" tone="stat-amber"/>
    </div>
    <div className="dashboard-grid admin-grid">
      <Panel title="Platform service areas" description="Planned areas and their current design status.">
        <div className="module-list">
          {[["Identity and access","Design defined","teal"],["Academic structure","Data confirmation required","amber"],["Academic intelligence","Historical data required","amber"],["Selection policy management","Approved policy required","amber"],["Reporting and audit","Design defined","teal"]].map(([name,status,tone]) => <div key={name}><span className={`module-dot dot-${tone}`}></span><b>{name}</b><Pill tone={tone}>{status}</Pill></div>)}
        </div>
      </Panel>
      <Panel title="Implementation readiness" description="Configuration tasks before a controlled deployment.">
        <div className="check-list">{["Confirm user roles and permission boundaries","Validate the academic structure and course catalogue","Obtain approved placement rules and policy versions","Confirm data access, privacy, and retention requirements","Configure production environment variables and secrets"].map((item,i) => <p key={item}><span>{String(i+1).padStart(2,"0")}</span>{item}</p>)}</div>
      </Panel>
    </div>
    <Notice title="Administrative authority">Technical system administration is separate from authority to modify official academic results or record official student-placement decisions.</Notice>
  </>;
}

function RecordsPage() {
  return <>
    <PageHeading eyebrow="STUDENT SERVICES" title="Academic records" description="A structured view of registrations, course attempts, and official results."/>
    <Panel title="Academic record" description="Only verified records from an authorized academic source will be shown here.">
      <div className="table-wrap"><table><thead><tr><th>Academic period</th><th>Course</th><th>Credit</th><th>Result</th><th>Record status</th></tr></thead><tbody><tr><td colSpan="5" className="empty-table-cell">No academic records are connected to this prototype.</td></tr></tbody></table></div>
    </Panel>
    <Notice>Official results will be displayed separately from analytical predictions. Students will only be able to access records permitted for their own account.</Notice>
  </>;
}
function PerformancePage() {
  return <>
    <PageHeading eyebrow="ACADEMIC INTELLIGENCE" title="Performance insights" description="Course-level academic risk and semester-level performance are treated as separate prediction tasks."/>
    <div className="two-panels">
      <Panel title="Course-level risk" description="An individual assessment for each registered course."><EmptyState icon="◎" title="No course predictions available">Course registrations, historical course-level data, and a validated model are required before risk can be estimated.</EmptyState></Panel>
      <Panel title="Semester-level performance" description="A separate estimate for overall semester performance."><EmptyState icon="⌁" title="No semester prediction available">A defined academic period, verified input data, and a validated semester-level model are required.</EmptyState></Panel>
    </div>
    <Notice title="Understanding predictions">Predictions are estimates, not grades or official academic decisions. When enabled, each output should identify its prediction task, date, model version, and available explanation.</Notice>
  </>;
}
function WorkloadPage() {
  return <>
    <PageHeading eyebrow="STUDENT PLANNING" title="Workload overview" description="Review registered course load and identify scheduling issues when verified data are available."/>
    <div className="stats-grid two-stats"><StatCard label="Registered credits" value="Not available" note="Requires current registrations" icon="▦"/><StatCard label="Timetable conflicts" value="Not assessed" note="Requires verified timetable data" icon="◷" tone="stat-amber"/></div>
    <Panel title="Course workload" description="Course credits and timetable information will be summarized here."><EmptyState icon="◷" title="No workload data available">The first implementation will use transparent credit calculations and timetable conflict checks. It will not claim to measure actual study effort without supporting data.</EmptyState></Panel>
  </>;
}
function StudyPlanPage() {
  const [tasks, setTasks] = useState([]);
  const [draft, setDraft] = useState("");
  const addTask = () => { const value = draft.trim(); if (value) { setTasks(items => [...items, { id: Date.now(), title: value, done: false }]); setDraft(""); } };
  const toggleTask = id => setTasks(items => items.map(item => item.id === id ? { ...item, done: !item.done } : item));
  return <>
    <PageHeading eyebrow="PERSONAL PLANNING" title="My study plan" description="Create and adjust a personal list of study activities. This local draft is not saved to a server."/>
    <Panel title="Plan activities" description="Add tasks that you want to organize for your semester.">
      <form className="task-form" onSubmit={e => {e.preventDefault();addTask();}}><label htmlFor="study-task">New study activity</label><div><input id="study-task" value={draft} onChange={e => setDraft(e.target.value)} placeholder="e.g. Review lecture notes for a course" maxLength={120}/><Button type="submit" disabled={!draft.trim()}>Add activity</Button></div></form>
      {tasks.length === 0 ? <EmptyState icon="✓" title="Your plan is empty">Add a study activity above. You can mark it complete or edit your plan as your priorities change.</EmptyState> :
        <div className="personal-task-list">{tasks.map(task => <label key={task.id} className={`personal-task ${task.done ? "task-done" : ""}`}><input type="checkbox" checked={task.done} onChange={() => toggleTask(task.id)}/><span>{task.title}</span><small>{task.done ? "Completed" : "To do"}</small></label>)}</div>}
    </Panel>
    <Notice title="Local prototype behavior">Study activities are held temporarily in this browser session only. Persistent storage, reminders, and rule-based suggestions will be implemented after requirements and backend services are connected.</Notice>
  </>;
}
function AdvisingPage() {
  return <>
    <PageHeading eyebrow="ACADEMIC SUPPORT" title="Advising" description="A future workspace for accessing permitted academic support and recording agreed follow-up actions."/>
    <Panel title="Available support" description="Contact routes and advisor availability must be confirmed by the university."><EmptyState icon="◉" title="Advising service is not connected">The prototype does not assign advisors or expose staff records. Approved advising workflows and role permissions will be configured during implementation.</EmptyState></Panel>
    <Notice>Advising information will only be accessible to the student and authorized personnel according to approved permissions.</Notice>
  </>;
}
function SelectionPage() {
  return <>
    <PageHeading eyebrow="PLACEMENT GUIDANCE" title="Selection guidance" description="Two distinct stages, each governed by its applicable approved university policy."/>
    <div className="two-panels">
      <Panel title="Stage One · University-wide field selection" description="For all eligible students participating in the university-wide field-selection process."><ul className="detail-list"><li>Review the approved field catalogue.</li><li>Record interests and field preferences.</li><li>Review eligibility and policy-based advisory comparisons.</li><li>Understand the criteria used in the guidance.</li></ul><Pill tone="teal">UNIVERSITY-WIDE STAGE</Pill></Panel>
      <Panel title="Stage Two · Engineering programme selection" description="Shown only to eligible students recorded as having selected Pre-Engineering, where a specific Engineering programme choice is required."><ul className="detail-list"><li>Review approved Engineering programme options.</li><li>Apply only verified academic criteria.</li><li>Show the applicable policy version and explanation.</li><li>Keep official placement decisions separate.</li></ul><Pill tone="amber">PRE-ENGINEERING ONLY</Pill></Panel>
    </div>
    <Notice title="Policy and eligibility notice">No eligibility result, threshold, programme ranking, or official placement decision is shown because the approved policies and placement-cycle data are not connected.</Notice>
  </>;
}

function AdminModule({ active }) {
  const content = {
    "Users & Roles": ["User accounts and permissions","Manage approved roles and access boundaries. User records and role assignments will be connected through the authenticated backend.","User directory is not connected"],
    "Academic Structure": ["Academic structure","Maintain the verified departments, programmes, courses, curricula, and academic periods required by the system.","Academic catalogue is not connected"],
    "Placement Policies": ["Placement policy management","Maintain versioned, approved field-selection and Pre-Engineering programme-selection policies. Recommendations remain separate from official decisions.","No approved policy is configured"],
    "Reports": ["Reports and analytics","Generate authorized summaries from verified academic, operational, and model-monitoring data.","No report data is available"],
    "Audit Logs": ["Audit logs","Review traceable records of sensitive administrative actions and protected data operations.","No audit events are connected"],
    "Settings": ["System settings","Configure technical preferences and environment-specific settings. Secrets will be stored in deployment environment variables, not in frontend code.","No production settings are connected"]
  };
  const [title, description, empty] = content[active] || ["Administration", "Administrative workspace.", "No data is connected"];
  return <>
    <PageHeading eyebrow="ADMINISTRATION" title={title} description={description}/>
    <Panel title={active} description="This screen defines the intended interface area for the implementation phase."><EmptyState icon="⚙" title={empty}>This is a design-level view. No live records can be viewed or modified from the prototype.</EmptyState></Panel>
    <Notice title="Access control">The Django backend will enforce permissions for every protected operation. Hiding a navigation item in React will not be treated as an authorization control.</Notice>
  </>;
}

function Workspace({ onHome }) {
  const [role, setRole] = useState("Student");
  const [active, setActive] = useState("Overview");
  const navigate = page => setActive(page);
  const admin = role === "Administrator";
  const studentPages = {
    "Academic Records": <RecordsPage/>,
    "Performance": <PerformancePage/>,
    "Workload": <WorkloadPage/>,
    "Study Plan": <StudyPlanPage/>,
    "Advising": <AdvisingPage/>,
    "Selection Guidance": <SelectionPage/>
  };
  const page = active === "Overview" ? (admin ? <AdminOverview navigate={navigate}/> : <StudentOverview navigate={navigate}/>) :
    admin ? <AdminModule key={active} active={active}/> : (studentPages[active] || <StudentOverview navigate={navigate}/>);
  return <div className="app-shell">
    <Sidebar active={active} setActive={setActive} role={role} onHome={onHome}/>
    <main className="main-area">
      <Topbar role={role} setRole={value => {setRole(value);setActive("Overview");}} active={active}/>
      <div className="page-content">{page}<footer className="workspace-footer"><span>Hawassa University · Institute of Technology</span><span>Interface prototype · No live university data connected</span></footer></div>
    </main>
  </div>;
}
export default function App() {
  const [workspace, setWorkspace] = useState(false);
  return workspace ? <Workspace onHome={() => setWorkspace(false)}/> : <Landing onEnter={() => setWorkspace(true)}/>;
}

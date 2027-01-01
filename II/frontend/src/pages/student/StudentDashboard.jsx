import { useState } from 'react'
import { Link } from 'react-router-dom'
import { CalendarClock, MessagesSquare, TriangleAlert } from 'lucide-react'
import GpaChart from '../../components/GpaChart.jsx'
import { Button, LoadError, Loading, Meter, Panel, Tag } from '../../components/ui.jsx'
import { formatDate, formatDay } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getStudentDashboard, setStudyTaskStatus } from '../../services/student.js'
import './student.css'

const ALERT_ICON = { warning: TriangleAlert, conflict: CalendarClock, info: MessagesSquare }
const ROMAN = { 1: 'I', 2: 'II', 3: 'III' }

export default function StudentDashboard() {
  const { data, error, loading, reload } = useAsync(getStudentDashboard)
  if (loading) return <Loading label="Loading your dashboard" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const { student, period } = data

  return (
    <>
      <header className="dash-head"><h1>Dashboard</h1>{!period && <p>No academic period is open right now.</p>}</header>

      <dl className="facts facts--tight">
        <div><dt>Programme</dt><dd>{student.programme_name}</dd></div>
        <div><dt>Department</dt><dd>{student.department_name}</dd></div>
        <div><dt>Year</dt><dd>{student.year ?? 'Not available'}</dd></div>
        <div><dt>Semester</dt><dd>{period ? `Semester ${ROMAN[period.semester] ?? period.semester}, ${period.academic_year}` : 'Not available'}</dd></div>
        <div><dt>Last data update</dt><dd>{student.last_updated ? formatDate(student.last_updated) : 'Not recorded'}</dd></div>
      </dl>

      <div className="dash">
        <div className="dash__col">
          <Performance data={data} />
          <Courses registrations={data.registrations} showWarnings={data.features.prediction} />
          <Deadlines deadlines={data.deadlines} credits={data.progress.registered_credits} />
        </div>
        <div className="dash__col">
          <Attention alerts={data.alerts} />
          <Progress progress={data.progress} />
          {data.features.study_plan && <StudyPlan initial={data.study_plan} />}
        </div>
      </div>
    </>
  )
}

function Performance({ data }) {
  const { estimate } = data
  return (
    <Panel title="Performance" action={<Link to="/student/academic-data">My academic data</Link>}>
      <div className="perf perf--wide">
        <div className="perf__numbers">
          <div className="figure"><span>Cumulative GPA</span><strong>{data.cumulative_gpa === null ? 'None yet' : data.cumulative_gpa.toFixed(2)}</strong><small>{data.cumulative_gpa === null ? 'No results entered yet.' : `Entered by you, after ${data.semester_summaries.length} semesters`}</small></div>
          {estimate && (
            <div className="figure figure--estimate"><span>This semester, estimated</span><strong>about {estimate.predicted_value.toFixed(1)}</strong><small>{estimate.explanation_summary} Made {formatDate(estimate.prediction_time)}, model {estimate.version_label}.</small></div>
          )}
        </div>
        <GpaChart summaries={data.semester_summaries} estimate={estimate} compact />
      </div>
    </Panel>
  )
}

function Attention({ alerts }) {
  return (
    <Panel className="dash__first" title="Needs your attention">
      {alerts.length === 0 ? <p className="muted">Nothing needs action right now.</p> : (
        <ul className="alerts">
          {alerts.map((a) => {
            const Icon = ALERT_ICON[a.kind]
            const isEstimate = a.estimate ?? a.kind === 'warning'
            return (
              <li key={a.id} className={`alerts__item alerts__item--${a.kind}${isEstimate ? ' alerts__item--estimate' : ''}`}>
                <Icon size={22} aria-hidden="true" />
                <div><h3>{a.title} {isEstimate && <Tag tone="estimate">Estimate</Tag>}</h3><p>{a.reason}</p><Link to={a.to}>{a.action}</Link></div>
              </li>
            )
          })}
        </ul>
      )}
    </Panel>
  )
}

function Courses({ registrations, showWarnings }) {
  return (
    <Panel title="Registered courses" action={<Link to="/student/academic-data">My academic data</Link>}>
      {registrations.length === 0 ? <p className="muted">No registered courses this semester.</p> : <table className="table table--stack">
          <thead><tr><th>Course</th><th className="num">Credits</th><th className="num">Marks so far</th>{showWarnings && <th>Early warning</th>}</tr></thead>
          <tbody>
            {registrations.map((r) => (
              <tr key={r.registration_id}>
                <td data-label="Course"><div><strong>{r.course_title}</strong><span className="sub">{r.course_code}</span></div></td>
                <td className="num" data-label="Credits">{r.credit_hours}</td>
                <td className="num" data-label="Marks so far">{r.score === null ? <span className="muted">None yet</span> : `${r.score} of ${r.assessed}`}</td>
                {showWarnings && <td data-label="Early warning">{r.is_early_warning ? <Tag tone="estimate">Review suggested</Tag> : <span className="muted">{r.score === null ? 'Not enough data' : 'No flag'}</span>}</td>}
              </tr>
            ))}
          </tbody>
      </table>}
    </Panel>
  )
}

function Progress({ progress: p }) {
  if (p.required_credits === null) {
    return (
      <Panel title="Degree progress" action={<Link to="/student/progress">Requirements</Link>}>
        <p className="big"><strong>{p.completed_credits}</strong> credits completed</p>
        <p className="muted">Programme requirements are not verified yet, so the remaining credits cannot be shown.</p>
      </Panel>
    )
  }
  const left = Math.max(0, p.required_credits - p.completed_credits - p.registered_credits)
  return (
    <Panel title="Degree progress" action={<Link to="/student/progress">Requirements</Link>}>
      <p className="big"><strong>{p.completed_credits}</strong> of {p.required_credits} credits completed</p>
      <Meter max={p.required_credits} label={`${p.completed_credits} completed, ${p.registered_credits} registered, ${left} remaining`} parts={[{ tone: 'done', value: p.completed_credits }, { tone: 'now', value: p.registered_credits }]} />
      <ul className="keys"><li><i className="key key--done" />Completed<b>{p.completed_credits}</b></li><li><i className="key key--now" />Registered now<b>{p.registered_credits}</b></li><li><i className="key" />Remaining<b>{left}</b></li></ul>
    </Panel>
  )
}

function Deadlines({ deadlines, credits }) {
  return (
    <Panel title="Coming up" note={`${credits} credits this semester`} action={<Link to="/student/workload">Workload</Link>}>
      {deadlines.length === 0 ? <p className="muted">No deadlines coming up.</p> : <ul className="deadlines">
        {deadlines.map((d) => {
          const { day, month } = formatDay(d.date)
          return <li key={d.id}><time dateTime={d.date}><strong>{day}</strong>{month}</time><div><h3>{d.title}</h3><p>{d.course}</p></div>{d.clash && <Tag tone="warning">Same day</Tag>}</li>
        })}
      </ul>}
    </Panel>
  )
}

// Figure 4.4: a task is started, then marked done. A completed task is final.
const NEXT = { not_started: { to: 'in_progress', label: 'Start' }, in_progress: { to: 'completed', label: 'Mark done' } }

function StudyPlan({ initial }) {
  const [tasks, setTasks] = useState(initial)
  const [error, setError] = useState(null)
  const done = tasks.filter((t) => t.item_status === 'completed').length
  const advance = async (task) => {
    const next = NEXT[task.item_status].to
    const put = (status) => setTasks((all) => all.map((t) => (t.study_plan_item_id === task.study_plan_item_id ? { ...t, item_status: status } : t)))
    put(next)
    setError(null)
    try { await setStudyTaskStatus(task.study_plan_item_id, next) } catch (e) { put(task.item_status); setError(e.message) }
  }
  return (
    <Panel title="Study plan" note={`${done} of ${tasks.length} tasks done`} action={<Link to="/student/study-plan">Edit plan</Link>}>
      {error && <p className="field__error" role="alert">{error}</p>}
      {tasks.length === 0 ? <p className="muted">No study tasks yet.</p> : (
        <ul className="tasks">
          {tasks.map((t) => {
            const step = NEXT[t.item_status]
            return (
              <li key={t.study_plan_item_id}>
                <label><input type="checkbox" checked={t.item_status === 'completed'} readOnly disabled /><span><b>{t.task}</b><small>{[t.course, t.duration_minutes ? `${t.duration_minutes} min` : null, t.item_status === 'in_progress' ? 'In progress' : null].filter(Boolean).join(', ')}</small></span></label>
                {step && <Button variant="quiet" size="sm" aria-label={`${step.label}: ${t.task}`} onClick={() => advance(t)}>{step.label}</Button>}
              </li>
            )
          })}
        </ul>
      )}
    </Panel>
  )
}

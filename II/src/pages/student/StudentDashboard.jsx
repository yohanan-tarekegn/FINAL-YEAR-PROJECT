import { useState } from 'react'
import { Link } from 'react-router-dom'
import { CalendarClock, MessagesSquare, TriangleAlert } from 'lucide-react'
import GpaChart from '../../components/GpaChart.jsx'
import { LoadError, Loading, Meter, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDate, formatDay } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getStudentDashboard, setStudyTaskStatus } from '../../services/student.js'
import './student.css'

const ALERT_ICON = { warning: TriangleAlert, conflict: CalendarClock, info: MessagesSquare }

export default function StudentDashboard() {
  const { data, error, loading, reload } = useAsync(getStudentDashboard)
  if (loading) return <Loading label="Loading your dashboard" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const { student, period } = data

  return (
    <>
      <PageHead title="Dashboard" note={`${period.semester}, ${period.academic_year}`} />

      <dl className="facts">
        <div><dt>Programme</dt><dd>{student.programme_name}</dd></div>
        <div><dt>Department</dt><dd>{student.department_name}</dd></div>
        <div><dt>Year</dt><dd>{student.year}</dd></div>
        <div><dt>Student number</dt><dd>{student.student_number}</dd></div>
        <div><dt>Standing</dt><dd>{student.academic_status}</dd></div>
      </dl>

      <div className="dash">
        <div className="dash__col">
          <Performance data={data} />
          <Courses registrations={data.registrations} />
          <Deadlines deadlines={data.deadlines} credits={data.progress.registered_credits} />
        </div>
        <div className="dash__col">
          <Attention alerts={data.alerts} />
          <Progress progress={data.progress} />
          <StudyPlan initial={data.study_plan} />
        </div>
      </div>
    </>
  )
}

function Performance({ data }) {
  const { estimate } = data
  return (
    <Panel title="Performance" action={<Link to="/student/records">All records</Link>}>
      <div className="perf">
        <div className="perf__numbers">
          <div className="figure"><span>Cumulative GPA</span><strong>{data.cumulative_gpa.toFixed(2)}</strong><small>Official, after {data.semester_summaries.length} semesters</small></div>
          {estimate && (
            <div className="figure figure--estimate"><span>This semester, estimated</span><strong>about {estimate.predicted_value.toFixed(1)}</strong><small>{estimate.explanation_summary} Made {formatDate(estimate.prediction_time)}, model {estimate.version_label}.</small></div>
          )}
        </div>
        <GpaChart summaries={data.semester_summaries} estimate={estimate} />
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
            return <li key={a.id} className={`alerts__item alerts__item--${a.kind}`}><Icon size={20} aria-hidden="true" /><div><h3>{a.title}</h3><p>{a.reason}</p><Link to={a.to}>{a.action}</Link></div></li>
          })}
        </ul>
      )}
    </Panel>
  )
}

function Courses({ registrations }) {
  return (
    <Panel title="Registered courses" action={<Link to="/student/courses">Course details</Link>}>
      <table className="table table--stack">
          <thead><tr><th>Course</th><th className="num">Credits</th><th className="num">Marks so far</th><th>Early warning</th></tr></thead>
          <tbody>
            {registrations.map((r) => (
              <tr key={r.registration_id}>
                <td data-label="Course"><div><strong>{r.course_title}</strong><span className="sub">{r.course_code}</span></div></td>
                <td className="num" data-label="Credits">{r.credit_hours}</td>
                <td className="num" data-label="Marks so far">{r.score === null ? <span className="muted">None yet</span> : `${r.score} of ${r.assessed}`}</td>
                <td data-label="Early warning">{r.is_early_warning ? <Tag tone="estimate">Review suggested</Tag> : <span className="muted">{r.score === null ? 'Not enough data' : 'No flag'}</span>}</td>
              </tr>
            ))}
          </tbody>
      </table>
    </Panel>
  )
}

function Progress({ progress: p }) {
  const left = p.required_credits - p.completed_credits - p.registered_credits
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
      <ul className="deadlines">
        {deadlines.map((d) => {
          const { day, month } = formatDay(d.date)
          return <li key={d.id}><time dateTime={d.date}><strong>{day}</strong>{month}</time><div><h3>{d.title}</h3><p>{d.course}</p></div>{d.clash && <Tag tone="warning">Same day</Tag>}</li>
        })}
      </ul>
    </Panel>
  )
}

function StudyPlan({ initial }) {
  const [tasks, setTasks] = useState(initial)
  const [error, setError] = useState(null)
  const done = tasks.filter((t) => t.completion_status === 'completed').length
  const toggle = async (task) => {
    const next = task.completion_status === 'completed' ? 'not_started' : 'completed'
    const put = (status) => setTasks((all) => all.map((t) => (t.study_plan_item_id === task.study_plan_item_id ? { ...t, completion_status: status } : t)))
    put(next)
    setError(null)
    try { await setStudyTaskStatus(task.study_plan_item_id, next) } catch (e) { put(task.completion_status); setError(e.message) }
  }
  return (
    <Panel title="Study plan" note={`${done} of ${tasks.length} tasks done this week`} action={<Link to="/student/study-plan">Edit plan</Link>}>
      {error && <p className="field__error" role="alert">{error}</p>}
      <ul className="tasks">
        {tasks.map((t) => (
          <li key={t.study_plan_item_id}><label><input type="checkbox" checked={t.completion_status === 'completed'} onChange={() => toggle(t)} /><span><b>{t.title}</b><small>{t.course}, {t.estimated_minutes} min</small></span></label></li>
        ))}
      </ul>
    </Panel>
  )
}

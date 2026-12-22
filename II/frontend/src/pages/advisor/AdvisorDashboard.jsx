import { Link } from 'react-router-dom'
import { LoadError, Loading, Message, PageHead, Panel } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getAdvisorDashboard } from '../../services/advising.js'

export default function AdvisorDashboard() {
  const { data, error, loading, reload } = useAsync(getAdvisorDashboard)
  if (loading) return <Loading label="Loading dashboard" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Dashboard" note="Advisees who may need attention." />
      <div className="stat-row">
        <Panel><p className="stat"><b>{data.advisees}</b>Advisees</p></Panel>
        <Panel><p className="stat"><b>{data.upcoming_sessions}</b>Planned sessions</p></Panel>
        <Panel><p className="stat"><b>{data.never_advised.length}</b>Not yet advised</p></Panel>
      </div>
      <Panel title="Advisees with no recorded session">
        {data.never_advised.length === 0 ? <p className="muted">Every advisee has had a session.</p> : <ul>{data.never_advised.map((s) => <li key={s.student_id}>{s.student_number}, {s.full_name}</li>)}</ul>}
      </Panel>
      <Panel title="Advisees with failed courses">
        {!data.pass_rule_configured ? <Message tone="info">Failed courses cannot be listed until the approved pass mark is entered in System Configuration.</Message>
          : data.with_failed_courses.length === 0 ? <p className="muted">No advisee has a failed course.</p>
          : <ul>{data.with_failed_courses.map((s) => <li key={s.student_id}>{s.student_number}, {s.full_name}: {s.failed_courses} failed</li>)}</ul>}
      </Panel>
      <p><Link to="/advisor/sessions">Record an advising session</Link></p>
    </>
  )
}

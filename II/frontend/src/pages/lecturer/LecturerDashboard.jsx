import { Link } from 'react-router-dom'
import { LoadError, Loading, PageHead, Panel } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getLecturerDashboard } from '../../services/lecturer.js'
import './lecturer.css'

export default function LecturerDashboard() {
  const { data, error, loading, reload } = useAsync(getLecturerDashboard)
  if (loading) return <Loading label="Loading dashboard" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Dashboard" note={data.period ? `Your courses in ${data.period}.` : 'You have no courses assigned in an open period.'} />
      <div className="stat-row">
        <Panel><p className="stat"><b>{data.courses.length}</b>Assigned courses</p></Panel>
        <Panel><p className="stat"><b>{data.total_students}</b>Registered students</p></Panel>
        <Panel><p className="stat"><b>{data.scores_missing}</b>Scores not yet recorded</p></Panel>
      </div>
      <Panel title="Assessments past their due date with scores missing">
        {data.awaiting_scores.length === 0 ? <p className="muted">Nothing is waiting.</p> : (
          <table className="table table--stack">
            <thead><tr><th>Course</th><th>Assessment</th><th>Due</th><th>Missing</th></tr></thead>
            <tbody>{data.awaiting_scores.map((a) => (
              <tr key={a.offering_id + a.title}><td data-label="Course">{a.course_code}</td><td data-label="Assessment">{a.title}</td><td data-label="Due">{formatDate(a.due_date)}</td><td data-label="Missing">{a.missing}</td></tr>
            ))}</tbody>
          </table>
        )}
      </Panel>
      <p><Link to="/lecturer/assessments">Open Assessment Information</Link></p>
    </>
  )
}

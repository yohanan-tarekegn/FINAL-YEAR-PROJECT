import { Link } from 'react-router-dom'
import { LoadError, Loading, PageHead, Panel } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getAdvisees } from '../../services/advising.js'

export default function AdviseesPage() {
  const { data, error, loading, reload } = useAsync(getAdvisees)
  if (loading) return <Loading label="Loading advisees" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Advisees" note="Students assigned to you." />
      <Panel>
        {data.length === 0 ? <p className="muted">No students are assigned to you yet. The administrator assigns advisors.</p> : (
          <table className="table table--stack">
            <thead><tr><th>Student number</th><th>Name</th><th>Programme</th><th>Admitted</th><th>Status</th><th>Last session</th></tr></thead>
            <tbody>{data.map((s) => (
              <tr key={s.student_id}><td data-label="Student number">{s.student_number}</td><td data-label="Name"><Link to={`/advisor/progress?student=${s.student_id}`}>{s.full_name}</Link></td>
                <td data-label="Programme">{s.programme}</td><td data-label="Admitted">{s.admission_year}</td><td data-label="Status">{s.academic_status}</td>
                <td data-label="Last session">{s.last_session ? formatDate(s.last_session) : <span className="muted">None</span>}</td></tr>
            ))}</tbody>
          </table>
        )}
      </Panel>
    </>
  )
}

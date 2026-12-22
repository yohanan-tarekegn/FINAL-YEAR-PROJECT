import { LoadError, Loading, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getStudentRecords } from '../../services/student.js'
import './student.css'

function Marks({ assessments }) {
  const done = assessments.filter((a) => a.score !== null)
  if (done.length === 0) return <span className="muted">None yet</span>
  return `${done.reduce((n, a) => n + a.score, 0)} of ${done.reduce((n, a) => n + a.weight, 0)}`
}

export default function RecordsPage() {
  const { data, error, loading, reload } = useAsync(getStudentRecords)
  if (loading) return <Loading label="Loading your records" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Academic Records" note="Official registrations and results by semester. Repeated courses keep every attempt." />
      {data.periods.length === 0 && <Panel><p className="muted">No registrations are recorded yet.</p></Panel>}
      {data.periods.map((p) => (
        <Panel key={p.label} title={p.label} note={p.status === 'open' ? 'Current semester' : undefined}>
          {p.summary ? (
            <p className="summary-line">
              Semester GPA <b>{p.summary.semester_gpa?.toFixed(2) ?? 'n/a'}</b> · Cumulative GPA <b>{p.summary.cumulative_gpa?.toFixed(2) ?? 'n/a'}</b> · {p.summary.semester_credits} credits counted <small>({p.summary.source})</small>
            </p>
          ) : <p className="summary-line muted">No official semester summary yet.</p>}
          <table className="table table--stack">
            <thead><tr><th>Course</th><th className="num">Credits</th><th>Attempt</th><th className="num">Marks so far</th><th>Official result</th></tr></thead>
            <tbody>
              {p.courses.map((c) => (
                <tr key={c.registration_id}>
                  <td data-label="Course"><div><strong>{c.course_title}</strong><span className="sub">{c.course_code}</span></div></td>
                  <td className="num" data-label="Credits">{c.credit_hours}</td>
                  <td data-label="Attempt">{c.attempt_number === 1 ? 'First' : <Tag tone="neutral">Attempt {c.attempt_number}</Tag>}{c.registration_status === 'withdrawn' && <Tag tone="warning">Withdrawn</Tag>}</td>
                  <td className="num" data-label="Marks so far"><Marks assessments={c.assessments} /></td>
                  <td data-label="Official result">
                    {c.final_result ? <><strong>{c.final_result.letter_grade ?? 'Recorded'}</strong>{c.final_result.grade_points !== null && <span className="sub">{c.final_result.grade_points.toFixed(2)} points, {formatDate(c.final_result.finalized_at)}</span>}</> : <span className="muted">Not final yet</span>}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </Panel>
      ))}
    </>
  )
}

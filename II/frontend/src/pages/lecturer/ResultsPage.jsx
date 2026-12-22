import { LoadError, Loading, PageHead, Panel } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getLecturerResults } from '../../services/lecturer.js'

export default function LecturerResultsPage() {
  const { data, error, loading, reload } = useAsync(getLecturerResults)
  if (loading) return <Loading label="Loading results" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Permitted Results" note="Final results of your own courses, for viewing only. Final results are maintained by authorized academic staff." />
      <Panel>
        {data.length === 0 ? <p className="muted">There are no final results for your courses yet.</p> : (
          <table className="table table--stack">
            <thead><tr><th>Period</th><th>Course</th><th>Student</th><th>Attempt</th><th>Total</th><th>Grade</th><th>Status</th></tr></thead>
            <tbody>{data.map((r, i) => (
              <tr key={i}><td data-label="Period">{r.period}</td><td data-label="Course">{r.course_code}</td><td data-label="Student">{r.student_number}, {r.full_name}</td>
                <td data-label="Attempt">{r.attempt_number}</td><td data-label="Total">{r.total_score ?? '-'}</td><td data-label="Grade">{r.letter_grade ?? '-'}</td><td data-label="Status">{r.result_status}</td></tr>
            ))}</tbody>
          </table>
        )}
      </Panel>
    </>
  )
}

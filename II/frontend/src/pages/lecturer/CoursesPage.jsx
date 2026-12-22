import { LoadError, Loading, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getLecturerCourses } from '../../services/lecturer.js'

export default function LecturerCoursesPage() {
  const { data, error, loading, reload } = useAsync(getLecturerCourses)
  if (loading) return <Loading label="Loading courses" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Assigned Courses" note="Course offerings assigned to you." />
      <Panel>
        {data.length === 0 ? <p className="muted">No courses are assigned to you yet. The administrator assigns instructors to offerings.</p> : (
          <table className="table table--stack">
            <thead><tr><th>Code</th><th>Course</th><th>Section</th><th>Period</th><th>Credits</th><th>Students</th><th>Assessments</th></tr></thead>
            <tbody>{data.map((c) => (
              <tr key={c.offering_id}>
                <td data-label="Code">{c.course_code}</td><td data-label="Course">{c.course_title}</td><td data-label="Section">{c.section}</td>
                <td data-label="Period">{c.period} {c.period_status === 'closed' && <Tag>Closed</Tag>}</td>
                <td data-label="Credits">{c.credit_hours}</td><td data-label="Students">{c.students}</td><td data-label="Assessments">{c.assessments}</td>
              </tr>
            ))}</tbody>
          </table>
        )}
      </Panel>
    </>
  )
}

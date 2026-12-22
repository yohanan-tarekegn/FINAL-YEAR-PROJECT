import { Link } from 'react-router-dom'
import { LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getStudentCourses } from '../../services/student.js'
import './student.css'

export default function CoursesPage() {
  const { data, error, loading, reload } = useAsync(getStudentCourses)
  if (loading) return <Loading label="Loading your courses" />
  if (error) return <LoadError error={error} onRetry={reload} />
  if (!data.curriculum) {
    return (
      <>
        <PageHead title="Courses" note="Course details and verified prerequisites." />
        <Message tone="info">Your programme requirements are not verified yet, so the course list cannot be shown.</Message>
      </>
    )
  }
  const groups = Object.entries(data.courses.reduce((acc, c) => {
    const key = c.recommended_year ? `Year ${c.recommended_year}` : 'No recommended year'
    ;(acc[key] ??= []).push(c)
    return acc
  }, {}))
  return (
    <>
      <PageHead title="Courses" note={`Courses in your curriculum (${data.curriculum.version_name}). Only prerequisites confirmed from approved documents are shown.`} action={<Link to="/student/progress">See your progress</Link>} />
      {groups.map(([group, courses]) => (
        <Panel key={group} title={group}>
          <table className="table table--stack">
            <thead><tr><th>Course</th><th className="num">Credits</th><th>Type</th><th>Semester</th><th>Prerequisites</th></tr></thead>
            <tbody>
              {courses.map((c) => (
                <tr key={c.course_code}>
                  <td data-label="Course"><div><strong>{c.course_title}</strong><span className="sub">{c.course_code}</span></div>{c.registered_now && <Tag tone="good">This semester</Tag>}</td>
                  <td className="num" data-label="Credits">{c.credit_hours}</td>
                  <td data-label="Type">{c.requirement_type}</td>
                  <td data-label="Semester">{c.recommended_semester ?? <span className="muted">Not set</span>}</td>
                  <td data-label="Prerequisites">{c.prerequisites.length ? c.prerequisites.map((p) => p.course_title).join(', ') : <span className="muted">None listed</span>}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </Panel>
      ))}
    </>
  )
}

import { useCallback } from 'react'
import { LoadError, Loading, PageHead, Panel } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getLecturerCourse } from '../../services/lecturer.js'
import OfferingPicker from './OfferingPicker.jsx'

function ClassList({ id }) {
  const { data, error, loading, reload } = useAsync(useCallback(() => getLecturerCourse(id), [id]))
  if (loading) return <Loading label="Loading class list" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <Panel title={`${data.course_code}, ${data.course_title}`} note={`${data.students.length} registered students`}>
      {data.students.length === 0 ? <p className="muted">No students are registered in this course.</p> : (
        <table className="table table--stack">
          <thead><tr><th>Student number</th><th>Name</th><th>Programme</th><th>Attempt</th></tr></thead>
          <tbody>{data.students.map((s) => (
            <tr key={s.registration_id}><td data-label="Student number">{s.student_number}</td><td data-label="Name">{s.full_name}</td><td data-label="Programme">{s.programme}</td><td data-label="Attempt">{s.attempt_number}</td></tr>
          ))}</tbody>
        </table>
      )}
    </Panel>
  )
}

export default function ClassListsPage() {
  return (
    <>
      <PageHead title="Class Lists" note="Students registered in your sections." />
      <OfferingPicker>{(id) => <ClassList id={id} />}</OfferingPicker>
    </>
  )
}

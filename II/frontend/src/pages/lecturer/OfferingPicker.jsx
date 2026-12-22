import { useState } from 'react'
import { Field, LoadError, Loading, Panel } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getLecturerCourses } from '../../services/lecturer.js'

/** Lets a lecturer choose one of their offerings, then renders `children(offeringId)`. */
export default function OfferingPicker({ children }) {
  const { data, error, loading, reload } = useAsync(getLecturerCourses)
  const [chosen, setChosen] = useState('')
  if (loading) return <Loading label="Loading courses" />
  if (error) return <LoadError error={error} onRetry={reload} />
  if (data.length === 0) return <Panel><p className="muted">No courses are assigned to you yet.</p></Panel>
  const id = chosen || data[0].offering_id
  return (
    <>
      <div className="course-pick">
        <Field as="select" label="Course" name="offering" value={id} onChange={(e) => setChosen(e.target.value)}>
          {data.map((c) => <option key={c.offering_id} value={c.offering_id}>{c.course_code}, {c.course_title} ({c.section}, {c.period})</option>)}
        </Field>
      </div>
      {children(id)}
    </>
  )
}

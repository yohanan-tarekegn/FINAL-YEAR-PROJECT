import { useCallback, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getAdviseeProgress, getAdvisees } from '../../services/advising.js'

const TONE = { completed: 'good', failed: 'danger', in_progress: 'neutral', outstanding: 'warning', result_recorded: 'neutral' }

function Progress({ id }) {
  const { data, error, loading, reload } = useAsync(useCallback(() => getAdviseeProgress(id), [id]))
  if (loading) return <Loading label="Loading progress" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const p = data.progress
  return (
    <>
      {!p.pass_rule_configured && <Message tone="info">The approved pass mark is not entered yet, so courses are shown as "result recorded" instead of passed or failed.</Message>}
      <Panel title="Semesters (official)">
        {data.semesters.length === 0 ? <p className="muted">No semester summaries.</p> : (
          <table className="table table--stack">
            <thead><tr><th>Period</th><th>Credits</th><th>Semester GPA</th><th>Cumulative GPA</th></tr></thead>
            <tbody>{data.semesters.map((s) => <tr key={s.period}><td data-label="Period">{s.period}</td><td data-label="Credits">{s.credits}</td><td data-label="Semester GPA">{s.semester_gpa ?? '-'}</td><td data-label="Cumulative GPA">{s.cumulative_gpa ?? '-'}</td></tr>)}</tbody>
          </table>
        )}
      </Panel>
      <Panel title="Curriculum courses" note={p.curriculum ? `${p.curriculum.version_name}, ${p.required_credits} required credits` : undefined}>
        {!p.curriculum ? <p className="muted">No verified curriculum is assigned to this student yet.</p> : (
          <table className="table table--stack">
            <thead><tr><th>Code</th><th>Course</th><th>Credits</th><th>Status</th><th>Attempts</th><th>Grade</th></tr></thead>
            <tbody>{p.courses.map((c) => (
              <tr key={c.course_code}><td data-label="Code">{c.course_code}</td><td data-label="Course">{c.course_title}</td><td data-label="Credits">{c.credit_hours}</td>
                <td data-label="Status"><Tag tone={TONE[c.status]}>{c.status.replaceAll('_', ' ')}</Tag></td><td data-label="Attempts">{c.attempts}</td><td data-label="Grade">{c.letter_grade ?? '-'}</td></tr>
            ))}</tbody>
          </table>
        )}
      </Panel>
    </>
  )
}

export default function StudentProgressPage() {
  const { data, error, loading, reload } = useAsync(getAdvisees)
  const [params, setParams] = useSearchParams()
  if (loading) return <Loading label="Loading advisees" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const id = params.get('student') || data[0]?.student_id
  return (
    <>
      <PageHead title="Student Progress" note="Official records of each advisee. Estimates are not shown here." />
      {data.length === 0 ? <Panel><p className="muted">No students are assigned to you yet.</p></Panel> : (
        <>
          <div className="course-pick">
            <Field as="select" label="Advisee" name="student" value={id} onChange={(e) => setParams({ student: e.target.value })}>
              {data.map((s) => <option key={s.student_id} value={s.student_id}>{s.student_number}, {s.full_name}</option>)}
            </Field>
          </div>
          <Progress key={id} id={id} />
        </>
      )}
    </>
  )
}

import { useCallback, useState } from 'react'
import { Button, Field, LoadError, Loading, Message, PageHead, Pager, Panel, Tag } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getCourses, getHistory, getStudents } from '../../services/lecturer.js'
import '../student/student.css'

const wrap = (loading, error, reload, data, render) =>
  loading && !data ? <Loading label="Loading" /> : error ? <LoadError error={error} onRetry={reload} /> : render()

export function MyCoursesPage() {
  const { data, error, loading, reload } = useAsync(getCourses)
  return (
    <>
      <PageHead title="My Courses" note="Sections listed under your name in the published class timetable." />
      {wrap(loading, error, reload, data, () => (
        <Panel>
          {data.courses.length === 0 ? <p className="muted">No section is listed under your name in a published class timetable.</p> : (
            <table className="table table--stack">
              <thead><tr><th>Course</th><th>Section</th><th>Semester</th><th>Students</th></tr></thead>
              <tbody>{data.courses.map((c) => <tr key={c.id}><td data-label="Course">{c.course_code}, {c.course_title}</td><td data-label="Section">{c.section}</td><td data-label="Semester">{c.period}</td><td data-label="Students">{c.students}</td></tr>)}</tbody>
            </table>
          )}
        </Panel>
      ))}
    </>
  )
}

export function MyStudentsPage() {
  const [course, setCourse] = useState('')
  const courses = useAsync(getCourses)
  const { data, error, loading, reload } = useAsync(useCallback(() => getStudents(course), [course]))
  return (
    <>
      <PageHead title="My Students" note="Students in the sections listed under your name, as the students entered them." />
      <Panel>
        <Field as="select" label="Course" value={course} onChange={(e) => setCourse(e.target.value)}>
          <option value="">All my courses</option>{courses.data?.courses.map((c) => <option key={c.id} value={c.id}>{c.course_code} section {c.section}, {c.period}</option>)}
        </Field>
      </Panel>
      {wrap(loading, error, reload, data, () => (
        <Panel>
          {data.students.length === 0 ? <p className="muted">No students are registered in these courses.</p> : (
            <table className="table table--stack">
              <thead><tr><th>Number</th><th>Name</th><th>Course</th><th>Section</th><th>Semester</th></tr></thead>
              <tbody>{data.students.map((s, i) => <tr key={i}><td data-label="Number">{s.student_number}</td><td data-label="Name">{s.full_name}</td><td data-label="Course">{s.course_code}</td><td data-label="Section">{s.section}</td><td data-label="Semester">{s.period}</td></tr>)}</tbody>
            </table>
          )}
        </Panel>
      ))}
    </>
  )
}

export function LecturerHistoryPage() {
  const courses = useAsync(getCourses)
  const [filters, setFilters] = useState({ course: '', section: '', student: '', risk: '' })
  const [applied, setApplied] = useState(filters)
  const [page, setPage] = useState(1)
  const { data, error, loading, reload } = useAsync(useCallback(() => getHistory({ ...applied, page }), [applied, page]))
  const change = (e) => setFilters((f) => ({ ...f, [e.target.name]: e.target.value }))
  return (
    <>
      <PageHead title="Prediction and Advice History" note="Course-level estimates and advice for students in the sections listed under your name. Each time you open a student's history it is recorded." />
      <Panel>
        <form className="form-row" onSubmit={(e) => { e.preventDefault(); setPage(1); setApplied(filters) }}>
          <Field as="select" label="Course" name="course" value={filters.course} onChange={change}>
            <option value="">All my courses</option>{courses.data?.courses.map((c) => <option key={c.id} value={c.id}>{c.course_code} section {c.section}, {c.period}</option>)}
          </Field>
          <Field label="Section" name="section" value={filters.section} onChange={change} />
          <Field label="Student (number or name)" name="student" value={filters.student} onChange={change} />
          <Field as="select" label="Risk result" name="risk" value={filters.risk} onChange={change}>
            <option value="">Any</option><option value="at_risk">At risk</option><option value="not_at_risk">Not at risk</option>
          </Field>
          <Button type="submit">Search</Button>
        </form>
      </Panel>
      {wrap(loading, error, reload, data, () => (
        <>
          <Message tone="info">{data.note} Estimates are not grades. A reason the student keeps private is shown only as "private".</Message>
          <Panel>
            {data.items.length === 0 ? <p className="muted">Nothing matches.</p> : (
              <div className="advice">{data.items.map((i, n) => (
                <article key={n} className={`advice__item${i.kind === 'prediction' ? ' estimate' : ''}`}>
                  <header><h3>{i.full_name} ({i.student_number}), {i.course_code} section {i.section}</h3><Tag tone={i.kind === 'prediction' ? 'estimate' : 'neutral'}>{i.kind === 'prediction' ? 'Estimate' : 'Advice'}</Tag></header>
                  {i.kind === 'prediction' ? (
                    <>
                      <p>{i.risk_class === 'at_risk' ? 'At risk' : i.risk_class === 'not_at_risk' ? 'Not at risk' : 'Not classified'}
                        {i.risk_probability != null && `, estimated probability ${Math.round(i.risk_probability * 100)}%`}{i.is_early_warning && <> <Tag tone="warning">Early warning</Tag></>}</p>
                      {i.indicators.length > 0 && <ul>{i.indicators.map((x, k) => <li key={k}>{x.text}{!x.private && `: ${x.direction}`}</li>)}</ul>}
                      <p className="sub">Model version {i.version_label}. {i.is_sample && 'Sample data. '}{formatDate(i.created_at)}</p>
                    </>
                  ) : (
                    <>
                      {i.advice_text.split('\n').map((l, k) => <p key={k}>{l}</p>)}
                      {i.private_reason && <p><Tag tone="neutral">Private</Tag> {i.private_note}</p>}
                      <p className="sub">Based on: {i.rule_basis} {formatDate(i.created_at)}</p>
                    </>
                  )}
                </article>
              ))}</div>
            )}
            <Pager paging={data.paging} onPage={setPage} />
          </Panel>
        </>
      ))}
    </>
  )
}

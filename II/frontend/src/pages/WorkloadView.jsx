import { Field, Message, Panel, Tag } from '../components/ui.jsx'
import { formatDate, formatDateTime } from '../config/format.js'

/** Renders the workload analysis returned by the server. A warning appears only when the server says a concern exists. */
export default function WorkloadView({ data, period, onPeriod }) {
  if (!data.eligible) return <Panel><p className="muted">Workload analysis is not available for this account.</p></Panel>
  if (!data.period) return <Panel><p className="muted">There is no open academic period.</p></Panel>
  const c = data.credits
  return (
    <>
      <div className="course-pick">
        <Field as="select" label="Academic period" name="period" value={period || data.period.id} onChange={(e) => onPeriod(e.target.value)}>
          {data.periods.map((p) => <option key={p.id} value={p.id}>{p.label}</option>)}
        </Field>
      </div>
      {data.rules_are_sample && <Message tone="info">Sample data: any pass mark, credit limit or deadline rule used here is a sample value until the university confirms it.</Message>}
      {data.notes.map((n, i) => <Message key={i} tone="info">{n}</Message>)}
      {data.has_concerns ? <Message tone="error">Possible workload concerns were found. Details are below.</Message>
        : <Message tone="success">No workload concern was found with the criteria currently set.</Message>}
      <Panel title="Credit load">
        <p><b>{c.total}</b> registered credits{c.limit != null && <> (limit {c.limit})</>} {c.concern && <Tag tone="danger">Above the limit</Tag>}</p>
        {c.courses.length === 0 ? <p className="muted">No registered courses in this period.</p> : (
          <table className="table table--stack"><thead><tr><th>Code</th><th>Course</th><th>Credits</th></tr></thead>
            <tbody>{c.courses.map((x) => <tr key={x.course_code}><td data-label="Code">{x.course_code}</td><td data-label="Course">{x.course_title}</td><td data-label="Credits">{x.credit_hours}</td></tr>)}</tbody></table>
        )}
        {data.scheduled_hours != null && <p className="muted">Scheduled class hours in the timetable: {data.scheduled_hours}.</p>}
      </Panel>
      <Panel title="Timetable overlaps">
        {data.timetable_overlaps.length === 0 ? <p className="muted">No overlaps found.</p> : <ul>{data.timetable_overlaps.map((o, i) => <li key={i}>{o.course_a} overlaps {o.course_b} on {formatDateTime(o.start)}.</li>)}</ul>}
      </Panel>
      <Panel title="Examination conflicts">
        {data.exam_conflicts.length === 0 ? <p className="muted">No conflicts found.</p> : <ul>{data.exam_conflicts.map((o, i) => <li key={i}>{o.course_a} conflicts with {o.course_b} on {formatDateTime(o.start)}.</li>)}</ul>}
      </Panel>
      <Panel title="Deadlines">
        {data.deadline_concentrations.map((d, i) => <Message key={i} tone="error">{d.count} deadlines between {formatDate(d.from)} and {formatDate(d.to)}: {d.items.join('; ')}.</Message>)}
        {data.deadlines.length === 0 ? <p className="muted">No assessment deadlines in this period.</p> : (
          <table className="table table--stack"><thead><tr><th>Due</th><th>Course</th><th>Assessment</th><th>Weight</th></tr></thead>
            <tbody>{data.deadlines.map((d, i) => <tr key={i}><td data-label="Due">{formatDate(d.due_date)}</td><td data-label="Course">{d.course_code}</td><td data-label="Assessment">{d.title}{d.scored && <> <Tag>Scored</Tag></>}</td><td data-label="Weight">{d.weight}</td></tr>)}</tbody></table>
        )}
      </Panel>
      {(data.repeated_courses.length > 0 || data.prerequisite_issues.length > 0) && (
        <Panel title="Repeated courses and prerequisites">
          <ul>{data.repeated_courses.map((r) => <li key={r}>Repeated course: {r}.</li>)}{data.prerequisite_issues.map((r) => <li key={r}>{r}</li>)}</ul>
        </Panel>
      )}
      {data.suggestions.length > 0 && <Panel title="Ways to reduce the pressure"><ul>{data.suggestions.map((s) => <li key={s}>{s}</li>)}</ul></Panel>}
    </>
  )
}

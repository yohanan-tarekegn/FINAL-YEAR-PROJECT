import { Field, Message, Panel, Tag } from '../components/ui.jsx'
import { formatDate, formatDateTime } from '../config/format.js'

/** Renders the workload analysis returned by the server. A warning appears only when the server says a concern exists. */
export default function WorkloadView({ data, period, onPeriod }) {
  if (!data.eligible) return <Panel><p className="muted">Workload analysis is not available for this account.</p></Panel>
  if (!data.period) return <Panel><p className="muted">There is no open academic period.</p></Panel>
  const c = data.credits
  const load = data.course_load
  const ACTION = { keep: 'Keep', drop: 'Drop and take when next offered', add: 'Add' }
  const LEVEL = { acceptable: 'Acceptable', heavy: 'Heavy', too_heavy: 'Too heavy' }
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
      {load && (
        <Panel title="Which courses to keep, drop or add" note={`Rule version ${load.rule_version}. Courses are suggested from the difficulty labels of the department, your earlier results and the published timetable.`}>
          <p>Load of this semester: <Tag tone={load.load_level === 'acceptable' ? 'good' : 'warning'}>{LEVEL[load.load_level]}</Tag>{' '}
            {load.difficult_limit != null && <>{load.difficult_count} difficult course(s), limit {load.difficult_limit}.</>}
            {load.add_drop_deadline && <> You can add or drop a course until {formatDate(load.add_drop_deadline)}.</>}</p>
          {load.notes.map((n) => <p key={n} className="muted">{n}</p>)}
          {load.suggestions.length > 0 && (
            <table className="table table--stack"><thead><tr><th>Course</th><th>Difficulty</th><th>Suggestion</th><th>Reason</th></tr></thead>
              <tbody>{load.suggestions.map((s) => <tr key={s.offering_id}><td data-label="Course">{s.course_code}, {s.title}</td><td data-label="Difficulty">{s.difficulty}</td>
                <td data-label="Suggestion"><Tag tone={s.action === 'keep' ? 'neutral' : 'warning'}>{ACTION[s.action]}</Tag></td><td data-label="Reason">{s.reason}</td></tr>)}</tbody></table>
          )}
          {load.warnings.map((w) => <Message key={w} tone="error">{w}</Message>)}
          {load.advice && <p>{load.advice}</p>}
          <Message tone="info">{load.notice}</Message>
        </Panel>
      )}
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

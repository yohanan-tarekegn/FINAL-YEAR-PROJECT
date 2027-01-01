import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Button, Message, Panel, Tag } from '../components/ui.jsx'
import { formatDate } from '../config/format.js'
import { requestPrediction } from '../services/studentTools.js'

const ORDINAL = { 1: 'first', 2: '2nd', 3: '3rd' }
const WHAT = { raises: 'raises the risk', lowers: 'lowers the risk' }
const WHAT_GPA = { raises: 'raises the estimate', lowers: 'lowers the estimate' }

function Indicators({ rows, gpa }) {
  if (!rows.length) return null
  return <ul className="indicators">{rows.map((r, i) => <li key={i}>{r.text}: {(gpa ? WHAT_GPA : WHAT)[r.direction]}{r.is_external && ' (from an external factor you stated)'}</li>)}</ul>
}

function Meta({ r }) {
  return (
    <>
      {r.not_used_note && <p className="muted">{r.not_used_note}</p>}
      <p className="muted">
        Model version {r.version_label}, generated {formatDate(r.generated_on)}. {r.is_sample && <Tag tone="neutral">Sample data</Tag>}
      </p>
    </>
  )
}

function CourseResult({ r }) {
  return (
    <div>
      <p>
        {r.is_early_warning ? <Tag tone="warning">Early warning</Tag> : <Tag tone="estimate">{r.risk_class === 'not_at_risk' ? 'Not at risk' : 'Estimate'}</Tag>}{' '}
        Estimated chance of a weak outcome: <b>{r.risk_probability != null ? `${Math.round(r.risk_probability * 100)}%` : 'not given'}</b>. This is an estimate, not a grade.
      </p>
      <Indicators rows={r.indicators} />
      <Meta r={r} />
    </div>
  )
}

/** Stored estimates only. They are drawn dashed and labelled so they are never mistaken for the results you entered. */
export default function PredictionsView({ data, onChanged }) {
  const [busy, setBusy] = useState(null)
  const [message, setMessage] = useState(null)
  const [confirming, setConfirming] = useState(null)
  if (!data.eligible) return <Panel><p className="muted">{data.detail ?? 'Predictions are not available for this programme.'}</p></Panel>
  const ask = async (key, body) => {
    setBusy(key); setMessage(null); setConfirming(null)
    try { const res = await requestPrediction(body); setMessage({ tone: res.detail ? 'info' : 'success', text: res.detail ?? 'The estimate was made.' }) } catch (e) { setMessage({ tone: 'error', text: e.message }) }
    setBusy(null); onChanged()
  }
  const noModel = !data.model_available.course && !data.model_available.semester
  return (
    <>
      <Message tone="info">{data.notice} They can be wrong and never change your data.</Message>
      {noModel && <Message tone="info">There is no approved prediction model yet, so no estimate can be made. Nothing you entered is affected.</Message>}
      {busy && <Message tone="info"><span role="status">Making your estimate. This can take a few seconds, please wait.</span></Message>}
      {message && <Message tone={message.tone}>{message.text}</Message>}
      <Panel title="Semester estimate" estimate action={<Button variant="outline" size="sm" disabled={busy === 'semester'} onClick={() => ask('semester', { kind: 'semester' })}>Estimate my semester GPA</Button>}>
        {data.semester
          ? <div><p><b>About {data.semester.predicted_gpa.toFixed(2)}</b> for {data.semester.period} <Tag tone="estimate">Estimate</Tag></p>
              <Indicators rows={data.semester.indicators} gpa /><Meta r={data.semester} /></div>
          : <p className="muted">No semester estimate yet.</p>}
      </Panel>
      <Panel title="Course estimates" estimate note={data.period ? `Courses you are taking in ${data.period}.` : undefined}>
        {data.courses.length === 0 ? <p className="muted">You have no courses in the current semester.</p> : data.courses.map((c) => (
          <div key={c.student_course_id} className="prediction-course">
            <header>
              <h3>{c.course_code}, {c.course_title}</h3>
              <Button variant="outline" size="sm" disabled={busy === c.student_course_id} onClick={() => setConfirming(c.student_course_id)}>Estimate this course</Button>
            </header>
            {confirming === c.student_course_id && (
              <Message tone="info">
                This is your {ORDINAL[c.attempt_number] ?? `${c.attempt_number}th`} attempt at this course. Is that correct?{' '}
                <Button size="sm" onClick={() => ask(c.student_course_id, { kind: 'course', student_course: c.student_course_id, confirmed_attempt: c.attempt_number })}>Yes, make the estimate</Button>{' '}
                <Link to="/student/academic-data">No, correct it</Link>
              </Message>
            )}
            {c.latest ? <CourseResult r={c.latest} /> : <p className="muted">No estimate yet.</p>}
          </div>
        ))}
      </Panel>
      {data.unsuccessful.length > 0 && (
        <Panel title="Requests without an estimate" note="A request that could not be completed produces no estimate.">
          <ul>{data.unsuccessful.map((u, i) => <li key={i}>{formatDate(u.requested_on)}: {u.status === 'failed' ? 'the service could not complete it' : 'not enough data or no approved model'}</li>)}</ul>
        </Panel>
      )}
    </>
  )
}

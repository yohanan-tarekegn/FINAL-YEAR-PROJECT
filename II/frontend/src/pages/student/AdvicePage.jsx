import { useCallback, useState } from 'react'
import { Button, Field, LoadError, Loading, Message, PageHead, Pager, Panel, Tag } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getAdvice, requestAdvice } from '../../services/studentTools.js'
import './student.css'

const MARKER = '[External factors] '
const TOPIC = { course_risk: 'Course at risk', course_choice: 'Course choice', repeated_course: 'Repeated courses', workload: 'Workload' }

function AdviceCard({ record }) {
  const [text, factor] = record.advice_text.split(MARKER)
  return (
    <article className="advice__item">
      <header><h3>{TOPIC[record.topic]}{record.course && `: ${record.course}`}</h3><Tag tone="neutral">{formatDate(record.created_at)}</Tag></header>
      {text.trim().split('\n').map((line, i) => <p key={i}>{line}</p>)}
      {factor && <p><strong>Your external factors.</strong> {factor}</p>}
      <p className="sub">Based on: {record.rule_basis}</p>
    </article>
  )
}

export default function AdvicePage() {
  const [page, setPage] = useState(1)
  const { data, error, loading, reload } = useAsync(useCallback(() => getAdvice(page), [page]))
  const [topic, setTopic] = useState('')
  const [course, setCourse] = useState('')
  const [problem, setProblem] = useState(null)
  const [latest, setLatest] = useState(null)
  const [busy, setBusy] = useState(false)
  if (loading) return <Loading label="Loading advice" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const chosen = data.topics.find((t) => t.value === topic)
  const ask = async (e) => {
    e.preventDefault(); setBusy(true); setProblem(null); setLatest(null)
    try { setLatest(await requestAdvice({ topic, student_course: chosen?.needs_course ? course : null })); await reload() } catch (err) { setProblem(err.message) } finally { setBusy(false) }
  }
  const past = data.history.filter((r) => r.id !== latest?.id)
  return (
    <>
      <PageHead title="Advice" note="Advice on a course at risk, course choice, repeated courses or workload, with the reasons for it." />
      <Message tone="info">{data.note} Advice is kept in your history.</Message>
      <Panel title="Ask for advice">
        {problem && <Message>{problem}</Message>}
        <form onSubmit={ask} className="form-row">
          <Field as="select" label="Topic" value={topic} onChange={(e) => setTopic(e.target.value)} required>
            <option value="">Choose a topic…</option>{data.topics.map((t) => <option key={t.value} value={t.value}>{t.label}</option>)}
          </Field>
          {chosen?.needs_course && (
            <Field as="select" label="Course" value={course} onChange={(e) => setCourse(e.target.value)} required>
              <option value="">Choose a course…</option>{data.courses.map((c) => <option key={c.student_course_id} value={c.student_course_id}>{c.label}</option>)}
            </Field>
          )}
          <Button type="submit" disabled={busy || !topic}>Get advice</Button>
        </form>
      </Panel>
      {latest && <Panel title="Your advice"><AdviceCard record={latest} /></Panel>}
      <Panel title="Earlier advice">
        {past.length === 0 ? <p className="muted">No earlier advice.</p> : <div className="advice">{past.map((r) => <AdviceCard key={r.id} record={r} />)}</div>}
        <Pager paging={data.paging} onPage={setPage} />
      </Panel>
    </>
  )
}

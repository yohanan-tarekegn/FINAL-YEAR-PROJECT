import { useCallback, useState } from 'react'
import { Field, LoadError, Loading, Message, PageHead, Pager, Panel, Tag } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getHistory } from '../../services/studentTools.js'
import './student.css'

const MARKER = '[External factors] '
const TOPIC = { course_risk: 'Course at risk', course_choice: 'Course choice', repeated_course: 'Repeated courses', workload: 'Workload' }

function Prediction({ r }) {
  return (
    <article className="advice__item estimate">
      <header><h3>{r.course_code ? `${r.course_code}, ${r.course_title}` : 'Semester estimate'}</h3><Tag tone="estimate">Estimate</Tag></header>
      <p>
        {r.predicted_gpa != null && <>About <b>{r.predicted_gpa.toFixed(2)}</b>. </>}
        {r.risk_probability != null && <>Estimated chance of a weak outcome <b>{Math.round(r.risk_probability * 100)}%</b>{r.is_early_warning && <> <Tag tone="warning">Early warning</Tag></>}. </>}
        This is an estimate, not a grade.
      </p>
      {r.indicators.length > 0 && <ul>{r.indicators.map((i, n) => <li key={n}>{i.text}: {i.direction}</li>)}</ul>}
      <p className="sub">{r.period}. Model version {r.version_label}, generated {formatDate(r.generated_on)}. {r.is_sample && 'Sample data.'}</p>
    </article>
  )
}

function Advice({ r }) {
  const [text, factor] = r.advice_text.split(MARKER)
  return (
    <article className="advice__item">
      <header><h3>{TOPIC[r.topic]}{r.course && `: ${r.course}`}</h3><Tag tone="neutral">{formatDate(r.created_at)}</Tag></header>
      {text.trim().split('\n').map((l, i) => <p key={i}>{l}</p>)}
      {factor && <p><strong>Your external factors.</strong> {factor}</p>}
      <p className="sub">Based on: {r.rule_basis}</p>
    </article>
  )
}

function Selection({ r }) {
  return (
    <article className="advice__item">
      <header><h3>{r.stage === 1 ? 'Field advice' : 'Department advice'}</h3><Tag tone="neutral">{formatDate(r.created_at)}</Tag></header>
      <p className="sub">{r.disclaimer}</p>
      <ol>{r.advice.map((a) => <li key={a.option.id}><b>{a.option.name}</b>, match {Math.round(a.match_score * 100)}%. Source: {a.option.source_note}</li>)}</ol>
    </article>
  )
}

export default function HistoryPage() {
  const [type, setType] = useState('predictions')
  const [period, setPeriod] = useState('')
  const [page, setPage] = useState(1)
  const { data, error, loading, reload } = useAsync(useCallback(() => getHistory(type, period, page), [type, period, page]))
  const Item = { predictions: Prediction, advice: Advice, selection: Selection }[type]
  return (
    <>
      <PageHead title="History" note="Your earlier predictions, course advice and selection advice. Nothing here can be changed." />
      <Panel>
        <div className="form-row">
          <Field as="select" label="What to show" value={type} onChange={(e) => { setType(e.target.value); setPage(1) }}>
            <option value="predictions">Predictions</option><option value="advice">Course advice</option><option value="selection">Selection advice</option>
          </Field>
          <Field as="select" label="Semester" value={period} onChange={(e) => { setPeriod(e.target.value); setPage(1) }}>
            <option value="">All semesters</option>{data?.periods.map((p) => <option key={p.id} value={p.id}>{p.label}</option>)}
          </Field>
        </div>
      </Panel>
      {loading && !data ? <Loading label="Loading history" /> : error ? <LoadError error={error} onRetry={reload} /> : (
        <>
          <Message tone="info">{data.note}</Message>
          <Panel>
            {data.items.length === 0
              ? <p className="muted">Nothing here yet. {type === 'predictions' ? 'Ask for an estimate on the Predictions page.' : type === 'advice' ? 'Ask for advice on the Advice page.' : 'Ask for selection advice on the Selection Advice page.'}</p>
              : <div className="advice">{data.items.map((r, i) => <Item key={r.id ?? i} r={r} />)}</div>}
            <Pager paging={data.paging} onPage={setPage} />
          </Panel>
        </>
      )}
    </>
  )
}

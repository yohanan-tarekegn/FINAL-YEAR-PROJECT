import { useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { cancelRequest, getSelection, saveRequest, startRequest, submitRequest } from '../../services/selection.js'
import './student.css'

const SOURCE = { grade_12: 'Grade 12', first_semester: 'First semester', second_semester: 'Second semester' }
const TYPE = { interest: 'Interest', strength: 'Strength', weakness: 'Weakness' }

function Advice({ request, kind }) {
  return (
    <Panel title={`Advice from ${formatDate(request.created_at)}`} note={`The most suitable ${kind}, best match first.`}>
      <Message tone="info">{request.disclaimer}</Message>
      <ol className="advice">
        {request.advice.map((a) => (
          <li key={a.option.id} className="advice__item">
            <header><h3>{a.rank}. {a.option.name}</h3><Tag tone="neutral">Match {Math.round(a.match_score * 100)}%</Tag></header>
            <div className="meter" role="img" aria-label={`Match ${Math.round(a.match_score * 100)} percent`}><span className="meter__part meter__part--done" style={{ width: `${a.match_score * 100}%` }} /></div>
            <p>{a.option.description}</p>
            {a.reasons_for.length > 0 && <><strong>For</strong><ul>{a.reasons_for.map((r) => <li key={r}>{r}</li>)}</ul></>}
            {a.reasons_against.length > 0 && <><strong>Against</strong><ul>{a.reasons_against.map((r) => <li key={r}>{r}</li>)}</ul></>}
            <p className="sub">
              {Math.round(a.coverage * 100)}% of the criteria could be checked{a.not_checked.length > 0 && <>; no result entered for {a.not_checked.join(', ')}</>}. Source: {a.option.source_note}
            </p>
          </li>
        ))}
      </ol>
    </Panel>
  )
}

function Form({ data, onDone }) {
  const open = data.open_request
  const [results, setResults] = useState(open?.results ?? [])
  const [profile, setProfile] = useState(open?.profile ?? [])
  const [problem, setProblem] = useState(null)
  const [missing, setMissing] = useState([])
  const [busy, setBusy] = useState(false)
  const setRow = (i, k, v) => setResults((r) => r.map((x, j) => (j === i ? { ...x, [k]: v } : x)))
  const has = (type, topic) => profile.some((p) => p.item_type === type && p.topic === topic)
  const toggle = (type, topic) => setProfile((p) => (has(type, topic) ? p.filter((x) => !(x.item_type === type && x.topic === topic)) : [...p, { item_type: type, topic }]))

  const run = async (submit) => {
    setBusy(true); setProblem(null); setMissing([])
    try {
      const req = open ?? await startRequest()
      await saveRequest(req.id, { results: results.map((r) => ({ ...r, score: r.score, maximum_score: r.maximum_score })), profile })
      if (submit) await submitRequest(req.id)
      await onDone(submit ? 'Advice prepared.' : 'Saved as a draft.')
    } catch (e) {
      if (e.status === 422) setMissing(e.details.missing); else setProblem(e.message)
      await onDone(null)
    } finally { setBusy(false) }
  }
  return (
    <Panel title={data.kind === 'fields' ? 'Ask for field advice' : 'Ask for department advice'} note={`Enter your ${data.required}, then choose your interests, strengths and weaknesses.`}>
      {problem && <Message>{problem}</Message>}
      {missing.length > 0 && <Message tone="info">{missing.join(' ')}</Message>}
      <h3>Your results</h3>
      {results.map((r, i) => (
        <div key={i} className="form-row">
          <Field as="select" label="Kind of result" value={r.result_source} onChange={(e) => setRow(i, 'result_source', e.target.value)}>{data.sources.map((s) => <option key={s} value={s}>{SOURCE[s]}</option>)}</Field>
          <Field as="select" label="Subject" value={r.subject} onChange={(e) => setRow(i, 'subject', e.target.value)}><option value="">Choose…</option>{data.subjects.map((s) => <option key={s}>{s}</option>)}</Field>
          <Field label="Your result" type="number" min="0" step="0.01" value={r.score} onChange={(e) => setRow(i, 'score', e.target.value)} />
          <Field label="Out of" type="number" min="1" step="0.01" value={r.maximum_score} onChange={(e) => setRow(i, 'maximum_score', e.target.value)} />
          <Button variant="quiet" size="sm" onClick={() => setResults((x) => x.filter((_, j) => j !== i))}>Remove</Button>
        </div>
      ))}
      <Button variant="outline" icon={Plus} onClick={() => setResults((r) => [...r, { result_source: data.sources[0], subject: '', score: '', maximum_score: 100 }])}>Add a result</Button>
      <h3>Your profile</h3>
      {['interest', 'strength', 'weakness'].map((type) => (
        <fieldset key={type} className="choices"><legend>{TYPE[type]}</legend>
          {data.topics.map((t) => <label key={t} className="check"><input type="checkbox" checked={has(type, t)} onChange={() => toggle(type, t)} /> {t}</label>)}
        </fieldset>
      ))}
      <div className="form-row">
        <Button disabled={busy} onClick={() => run(true)}>Get advice</Button>
        <Button variant="outline" disabled={busy} onClick={() => run(false)}>Save draft</Button>
        {open && <Button variant="quiet" disabled={busy || open.status !== 'draft'} onClick={async () => { await cancelRequest(open.id); await onDone('Draft cancelled.') }}>Cancel draft</Button>}
      </div>
    </Panel>
  )
}

export default function SelectionAdvicePage() {
  const { data, error, loading, reload } = useAsync(getSelection)
  const [notice, setNotice] = useState(null)
  const [formKey, setFormKey] = useState(0)
  if (loading) return <Loading label="Loading selection advice" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const done = async (text) => { await reload(); setFormKey((k) => k + 1); setNotice(text) }
  if (!data.eligible) return <><PageHead title="Selection Advice" /><Message tone="info">{data.reason}</Message></>
  return (
    <>
      <PageHead title="Selection Advice" note={`Advice on ${data.kind}. It is advice only, not a placement decision.`} />
      <Message tone="info">{data.disclaimer}</Message>
      {notice && <Message tone="success">{notice}</Message>}
      {!data.options_available
        ? <Panel><p className="muted">The information about the {data.kind} has not been loaded yet, so advice cannot be given.</p></Panel>
        : <Form key={formKey} data={data} onDone={done} />}
      {data.latest_advice && <Advice request={data.latest_advice} kind={data.kind} />}
      {data.options_available && (
        <Panel title={`The ${data.kind} compared`} note="Taken from the published university information loaded at setup.">
          <ul>{data.options.map((o) => <li key={o.id}><strong>{o.name}</strong>: {o.description} <span className="sub">Source: {o.source_note}</span></li>)}</ul>
        </Panel>
      )}
    </>
  )
}

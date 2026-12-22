import { useState } from 'react'
import { Button, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDate, formatDateTime } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getSelection, runEvaluation, savePreferences } from '../../services/placement.js'

const TITLES = { stage_one: 'Stage One: university-wide field selection', stage_two: 'Stage Two: Engineering programme selection' }

function Result({ evaluation }) {
  if (evaluation.status === 'blocked') {
    return (
      <Message tone="warning">
        No guidance could be given, because:
        <ul>{evaluation.reasons.map((r) => <li key={r}>{r}</li>)}</ul>
      </Message>
    )
  }
  return (
    <div className="estimate-box">
      <p><Tag tone="estimate">Advice only</Tag> Evaluated {formatDateTime(evaluation.evaluated_at)}. This is not a placement decision.</p>
      <p className="muted">Based on policy "{evaluation.policy_version.name}", version {evaluation.policy_version.version_number}
        {evaluation.policy_version.reference && ` (${evaluation.policy_version.reference})`}. Your latest official results: {evaluation.basis.official_results.period ?? 'none recorded'},
        cumulative GPA {evaluation.basis.official_results.cumulative_gpa ?? 'not recorded'}.</p>
      {evaluation.basis.criteria_text && <details><summary>Policy criteria used</summary><p>{evaluation.basis.criteria_text}</p></details>}
      <ol>{evaluation.comparison.map((c, i) => <li key={i}>{c.explanation}</li>)}</ol>
    </div>
  )
}

function Stage({ stage, data, onChanged }) {
  const [chosen, setChosen] = useState(data.preferences.map((p) => ({ id: p.id, interest_notes: p.interest_notes })))
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState(null)
  const [notice, setNotice] = useState(null)
  const nameOf = (id) => data.catalogue.find((c) => c.id === id)?.name ?? id
  const move = (i, d) => setChosen((c) => { const n = [...c]; [n[i], n[i + d]] = [n[i + d], n[i]]; return n })
  const run = async (evaluate) => {
    setBusy(true)
    setError(null)
    try {
      await savePreferences(stage, chosen)
      if (evaluate) await runEvaluation(stage)
      await onChanged()
      setNotice(evaluate ? 'Guidance updated.' : 'Preferences saved.')
    } catch (e) { setError(e.message) } finally { setBusy(false) }
  }

  if (!data.available) return <Panel title={TITLES[stage]}><p className="muted">{data.unavailable_reason}</p></Panel>
  return (
    <Panel title={TITLES[stage]}>
      {!data.policy_ready && <Message tone="info">{data.policy_reason ?? 'The policy for this stage is not ready.'} You can still save your preferences, but no guidance is produced until it is.</Message>}
      {error && <Message>{error}</Message>}
      {notice && <Message tone="success">{notice}</Message>}
      {data.decision && (
        <Message tone="info">
          <b>Official decision (separate from the advice below):</b> {data.decision.status.replace('_', ' ')}{data.decision.name && `, ${data.decision.name}`}
          {data.decision.reference && `. Reference ${data.decision.reference}`}. Recorded {formatDate(data.decision.decided_on)}.
        </Message>
      )}
      <h3>Your choices, in order of preference</h3>
      {chosen.length === 0 ? <p className="muted">Nothing chosen yet. Add options from the list below.</p> : (
        <ol className="rank-list">
          {chosen.map((c, i) => (
            <li key={c.id}>
              <div><b>{nameOf(c.id)}</b>
                <Button variant="quiet" size="sm" disabled={i === 0} onClick={() => move(i, -1)} aria-label={`Move ${nameOf(c.id)} up`}>Up</Button>
                <Button variant="quiet" size="sm" disabled={i === chosen.length - 1} onClick={() => move(i, 1)} aria-label={`Move ${nameOf(c.id)} down`}>Down</Button>
                <Button variant="quiet" size="sm" onClick={() => setChosen((x) => x.filter((y) => y.id !== c.id))} aria-label={`Remove ${nameOf(c.id)}`}>Remove</Button></div>
              <Field as="textarea" label={`Why ${nameOf(c.id)} interests you (optional)`} name={`notes-${c.id}`} maxLength={1000} value={c.interest_notes}
                onChange={(e) => setChosen((x) => x.map((y) => (y.id === c.id ? { ...y, interest_notes: e.target.value } : y)))} />
            </li>
          ))}
        </ol>
      )}
      <h3>Available options</h3>
      <ul className="option-list">
        {data.catalogue.map((o) => (
          <li key={o.id}><b>{o.name}</b>{o.description && <span className="muted"> {o.description}</span>}
            <Button variant="outline" size="sm" disabled={chosen.some((c) => c.id === o.id)} onClick={() => setChosen((x) => [...x, { id: o.id, interest_notes: '' }])}>Add {o.name}</Button></li>
        ))}
      </ul>
      <div className="form-actions">
        <Button variant="outline" disabled={busy || chosen.length === 0} onClick={() => run(false)}>Save preferences</Button>
        <Button disabled={busy || chosen.length === 0} onClick={() => run(true)}>Get guidance</Button>
      </div>
      {data.evaluation && <Result evaluation={data.evaluation} />}
    </Panel>
  )
}

export default function SelectionPage() {
  const { data, error, loading, reload } = useAsync(getSelection)
  return (
    <>
      <PageHead title="Selection Guidance" note="Compare fields and programmes using the verified university policy. Guidance is advice. Official decisions are made by placement personnel." />
      {loading ? <Loading label="Loading selection guidance" /> : error ? <LoadError error={error} onRetry={reload} /> : !data.cycle ? (
        <Panel><p>No selection cycle is open right now. Guidance appears here when placement personnel open one.</p></Panel>
      ) : (
        <>
          <p className="muted">{data.cycle.name}, {data.cycle.academic_year}</p>
          {['stage_one', 'stage_two'].map((s) => <Stage key={`${s}-${data.stages[s].evaluation?.evaluation_id}-${data.stages[s].available}`} stage={s} data={data.stages[s]} onChanged={reload} />)}
        </>
      )}
    </>
  )
}

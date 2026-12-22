import { useState } from 'react'
import { Button, LoadError, Loading, Message, PageHead, Panel } from '../../components/ui.jsx'
import { formatDate, formatDateTime } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { askGuidance, getStudentAdvising } from '../../services/advising.js'

export default function AdvisingPage() {
  const { data, error, loading, reload } = useAsync(getStudentAdvising)
  const [answer, setAnswer] = useState(null)
  const [problem, setProblem] = useState(null)
  const [busy, setBusy] = useState(false)
  if (loading) return <Loading label="Loading advising" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const ask = async (topic) => {
    setBusy(true); setProblem(null)
    try { setAnswer(await askGuidance(topic)) } catch (e) { setProblem(e.message) } finally { setBusy(false) }
  }
  return (
    <>
      <PageHead title="Advising" note="Guidance from your official records and the verified curriculum, and advice from your advisor." />
      <Panel title="Your advisor">
        {data.advisor ? <p>{data.advisor.name}, since {formatDate(data.advisor.assigned_from)}.</p> : <p className="muted">No advisor is assigned to you yet. Please contact your department.</p>}
      </Panel>
      <Panel title="Ask for guidance" note="Choose a topic. Answers come from your records and verified rules, not from guesses.">
        {problem && <Message>{problem}</Message>}
        <div className="topic-buttons">
          {data.topics.map((t) => <Button key={t.topic} variant="outline" disabled={busy} onClick={() => ask(t.topic)}>{t.label}</Button>)}
        </div>
        {answer && (
          <div className="guidance" aria-live="polite">
            <h3>{answer.title}</h3>
            <ul>{answer.findings.map((f, i) => <li key={i}>{f}</li>)}</ul>
            {answer.basis.length > 0 && <><h4>What this is based on</h4><ul className="muted">{answer.basis.map((b, i) => <li key={i}>{b}</li>)}</ul></>}
            {answer.referral.needed && (
              <Message tone="info">{answer.referral.reason} {answer.referral.advisor_name ? `Please talk to your advisor, ${answer.referral.advisor_name}.` : 'No advisor is assigned to you yet; contact your department.'}</Message>
            )}
          </div>
        )}
      </Panel>
      <Panel title="Advice from your advisor">
        {data.recommendations.length === 0 ? <p className="muted">No advice has been recorded yet.</p> : (
          <ul className="advice">{data.recommendations.map((r, i) => (
            <li key={i}><p>{r.recommendation_text}</p><p className="muted">{r.recommendation_type.replaceAll('_', ' ')} · {r.advisor ?? 'Advisor'} · {formatDate(r.created_at)}</p></li>
          ))}</ul>
        )}
      </Panel>
      <Panel title="Advising sessions">
        {data.sessions.length === 0 ? <p className="muted">No sessions recorded.</p> : <ul>{data.sessions.map((s, i) => <li key={i}>{formatDateTime(s.session_datetime)} with {s.advisor}</li>)}</ul>}
      </Panel>
    </>
  )
}

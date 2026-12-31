import { useCallback, useState } from 'react'
import { Send } from 'lucide-react'
import { Button, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getPeriods, getReadiness, publishPeriod } from '../../services/registrar.js'

function Readiness({ period, onPublished }) {
  const load = useCallback(() => getReadiness(period.id), [period.id])
  const { data, error, loading, reload } = useAsync(load)
  const [problem, setProblem] = useState(null)
  if (loading) return <Loading label="Checking the schedule" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const publish = async () => { setProblem(null); try { await publishPeriod(period.id); await onPublished() } catch (e) { setProblem(e.message) } }
  return (
    <Panel title={`${period.label}: ${formatDate(period.start_date)} to ${formatDate(period.end_date)}`} note="Review the checks, then publish. Students see the schedule only after you publish.">
      {problem && <Message>{problem}</Message>}
      <ul className="checks">{data.checks.map((c, i) => (
        <li key={i}><Tag tone={c.ok ? 'good' : c.blocking ? 'danger' : 'warning'}>{c.ok ? 'OK' : c.blocking ? 'Must fix' : 'Check'}</Tag> {c.text}</li>
      ))}</ul>
      {period.status === 'draft'
        ? <Button icon={Send} disabled={!data.can_publish} onClick={publish}>Publish to students</Button>
        : <Message tone="info">This semester is already published. Changes you make to its timetables are visible to students at once.</Message>}
    </Panel>
  )
}

export default function PublishSchedulePage() {
  const { data, error, loading, reload } = useAsync(getPeriods)
  const [chosen, setChosen] = useState(null)
  if (loading) return <Loading label="Loading semesters" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const usable = data.periods.filter((p) => p.status !== 'closed')
  const period = usable.find((p) => p.id === chosen) ?? usable[0]
  return (
    <>
      <PageHead title="Publish Schedule" note="Check a schedule and publish it to students." />
      {!period ? <Panel><p className="muted">There is no semester to publish. Add one under Academic Periods.</p></Panel> : (
        <>
          <Panel><Field as="select" label="Semester" value={period.id} onChange={(e) => setChosen(e.target.value)}>
            {usable.map((p) => <option key={p.id} value={p.id}>{p.label} ({p.status})</option>)}
          </Field></Panel>
          <Readiness key={period.id + period.status} period={period} onPublished={reload} />
        </>
      )}
    </>
  )
}

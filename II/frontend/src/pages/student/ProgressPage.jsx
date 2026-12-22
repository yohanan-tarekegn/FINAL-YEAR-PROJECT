import { LoadError, Loading, Message, Meter, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getStudentProgress } from '../../services/student.js'
import './student.css'

const STATUS = {
  completed: { label: 'Completed', tone: 'good' },
  result_recorded: { label: 'Result recorded', tone: 'neutral' },
  in_progress: { label: 'In progress', tone: 'neutral' },
  failed: { label: 'Failed, to repeat', tone: 'warning' },
  outstanding: { label: 'Not taken yet', tone: 'neutral' },
}
const ORDER = ['completed', 'result_recorded', 'in_progress', 'failed', 'outstanding']

export default function ProgressPage() {
  const { data, error, loading, reload } = useAsync(getStudentProgress)
  if (loading) return <Loading label="Loading your progress" />
  if (error) return <LoadError error={error} onRetry={reload} />
  if (!data.curriculum) {
    return (
      <>
        <PageHead title="Progress" note="Completed and remaining programme requirements." />
        <Message tone="info">Your programme requirements are not verified yet, so progress cannot be shown.</Message>
      </>
    )
  }
  const credits = (k) => data.totals[k]?.credits ?? 0
  const done = credits('completed') + credits('result_recorded')
  return (
    <>
      <PageHead title="Progress" note={`Requirements of your curriculum (${data.curriculum.version_name}).`} />
      {!data.pass_rule_configured && <Message tone="info">The pass rule is not configured yet, so courses with a final result are shown as “Result recorded”, not as passed or failed.</Message>}
      <Panel title="Credits">
        <p className="big"><strong>{done}</strong> of {data.required_credits} credits {data.pass_rule_configured ? 'completed' : 'with a recorded result'}</p>
        <Meter max={data.required_credits} label={`${done} done, ${credits('in_progress')} in progress`} parts={[{ tone: 'done', value: done }, { tone: 'now', value: credits('in_progress') }]} />
        <ul className="keys">
          {ORDER.filter((k) => data.totals[k]).map((k) => <li key={k}>{STATUS[k].label}<b>{data.totals[k].credits} credits, {data.totals[k].courses} courses</b></li>)}
        </ul>
      </Panel>
      <Panel title="Every course in your curriculum">
        <table className="table table--stack">
          <thead><tr><th>Course</th><th className="num">Credits</th><th>Status</th><th>Attempts</th><th>Grade</th></tr></thead>
          <tbody>
            {[...data.courses].sort((a, b) => ORDER.indexOf(a.status) - ORDER.indexOf(b.status)).map((c) => (
              <tr key={c.course_code}>
                <td data-label="Course"><div><strong>{c.course_title}</strong><span className="sub">{c.course_code}</span></div></td>
                <td className="num" data-label="Credits">{c.credit_hours}</td>
                <td data-label="Status"><Tag tone={STATUS[c.status].tone}>{STATUS[c.status].label}</Tag></td>
                <td data-label="Attempts">{c.attempts || <span className="muted">None</span>}</td>
                <td data-label="Grade">{c.letter_grade ?? <span className="muted">None yet</span>}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </Panel>
    </>
  )
}

import { Download, Printer } from 'lucide-react'
import GpaChart from '../../components/GpaChart.jsx'
import { Button, LoadError, Loading, Message, Meter, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { API_BASE } from '../../config/env.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getStudentProgress } from '../../services/student.js'
import './student.css'

const STATUS = {
  completed: { label: 'Completed', tone: 'good' },
  result_entered: { label: 'Grade entered', tone: 'neutral' },
  in_progress: { label: 'In progress', tone: 'neutral' },
  planned: { label: 'Planned', tone: 'neutral' },
  failed: { label: 'Failed, to repeat', tone: 'warning' },
  outstanding: { label: 'Not taken yet', tone: 'neutral' },
}
const ORDER = ['failed', 'in_progress', 'planned', 'outstanding', 'result_entered', 'completed']

export default function ProgressPage() {
  const { data, error, loading, reload } = useAsync(getStudentProgress)
  if (loading) return <Loading label="Loading your progress" />
  if (error) return <LoadError error={error} onRetry={reload} />
  if (!data.curriculum) {
    return (
      <>
        <PageHead title="Progress" note="Completed, failed, repeated and outstanding courses." />
        <Message tone="info">Choose your programme under My Academic Data first. Progress is shown against its published curriculum.</Message>
      </>
    )
  }
  const credits = (k) => data.totals[k]?.credits ?? 0
  const done = credits('completed') + credits('result_entered')
  return (
    <>
      <PageHead title="Progress" note={`Based on what you entered, against your curriculum (${data.curriculum.version_label}). This is student-reported, not an official record.`}
        action={<div className="no-print">
          <Button as="a" variant="outline" icon={Download} href={`${API_BASE}/students/me/progress/download/`}>Download CSV</Button>{' '}
          <Button variant="outline" icon={Printer} onClick={() => window.print()}>Print</Button>
        </div>} />
      {data.rules_are_sample && <Message tone="info">Sample data: the pass mark used here is a sample value until the university confirms it.</Message>}
      {!data.pass_rule_configured && <Message tone="info">The pass mark is not configured yet, so courses with a grade are shown as “Grade entered”, not as passed or failed.</Message>}
      <Panel title="Credits">
        <p className="big"><strong>{done}</strong> of {data.required_credits} credits {data.pass_rule_configured ? 'completed' : 'with a grade entered'}</p>
        <Meter max={data.required_credits} label={`${done} done, ${credits('in_progress')} in progress`} parts={[{ tone: 'done', value: done }, { tone: 'now', value: credits('in_progress') }]} />
        <ul className="keys">
          {ORDER.filter((k) => data.totals[k]).map((k) => <li key={k}>{STATUS[k].label}<b>{data.totals[k].credits} credits, {data.totals[k].courses} courses</b></li>)}
        </ul>
      </Panel>
      {data.gpa_trend.length > 0 && (
        <Panel title="GPA trend" note="Semester GPA as you entered it.">
          <GpaChart summaries={data.gpa_trend} estimate={null} />
        </Panel>
      )}
      <Panel title="Every course in your curriculum">
        <table className="table table--stack">
          <thead><tr><th>Course</th><th>Planned</th><th className="num">Credits</th><th>Status</th><th>Attempts</th><th>Grade</th></tr></thead>
          <tbody>
            {[...data.courses].sort((a, b) => ORDER.indexOf(a.status) - ORDER.indexOf(b.status)).map((c) => (
              <tr key={c.course_code}>
                <td data-label="Course"><div><strong>{c.title}</strong><span className="sub">{c.course_code}{c.is_required ? '' : ', elective'}</span></div></td>
                <td data-label="Planned">Year {c.year_level}, semester {c.semester}</td>
                <td className="num" data-label="Credits">{c.credit_hours}</td>
                <td data-label="Status"><Tag tone={STATUS[c.status].tone}>{STATUS[c.status].label}</Tag>{c.repeated && <> <Tag tone="warning">Repeated</Tag></>}</td>
                <td data-label="Attempts">{c.attempts || <span className="muted">None</span>}</td>
                <td data-label="Grade">{c.final_grade ?? <span className="muted">None yet</span>}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </Panel>
    </>
  )
}

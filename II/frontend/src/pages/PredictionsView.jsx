import { Message, Panel, Tag } from '../components/ui.jsx'
import { formatDate } from '../config/format.js'

/** Stored estimates only. They are drawn dashed and labelled so they are never mistaken for official results. */
export default function PredictionsView({ data }) {
  if (!data.eligible) return <Panel><p className="muted">Predictions are not available for this programme.</p></Panel>
  if (!data.model_available) {
    return (
      <Panel>
        <h2>No approved prediction model yet</h2>
        <p>Predictions will appear here once the university approves a prediction model. Until then nothing is estimated, and your official results are not affected.</p>
      </Panel>
    )
  }
  const none = data.semester_estimates.length === 0 && data.course_estimates.length === 0
  return (
    <>
      <Message tone="info">These are estimates, not official results. They can be wrong and never change your grades.</Message>
      {none && <Panel><p className="muted">No estimate has been produced yet.</p></Panel>}
      {data.semester_estimates.length > 0 && (
        <Panel title="Semester estimate" estimate>
          {data.semester_estimates.map((e, i) => (
            <div key={i}><p><b>About {e.predicted_value.toFixed(1)}</b> for {e.period} <Tag tone="estimate">Estimate</Tag></p>
              {e.explanation_summary && <p>{e.explanation_summary}</p>}
              <p className="muted">Model version {e.version_label}, generated {formatDate(e.generated_on)}{e.confidence != null && `, confidence ${Math.round(e.confidence * 100)}%`}.</p></div>
          ))}
        </Panel>
      )}
      {data.course_estimates.length > 0 && (
        <Panel title="Course risk estimates" estimate>
          <table className="table table--stack">
            <thead><tr><th>Course</th><th>Estimate</th><th>Why</th><th>Model</th></tr></thead>
            <tbody>{data.course_estimates.map((c, i) => (
              <tr key={i}><td data-label="Course">{c.course_code}, {c.course_title}</td>
                <td data-label="Estimate">{c.is_early_warning ? <Tag tone="warning">Early warning</Tag> : <Tag tone="estimate">{c.category ?? 'No warning'}</Tag>}</td>
                <td data-label="Why">{c.explanation_summary || '-'}</td><td data-label="Model">{c.version_label}, {formatDate(c.generated_on)}</td></tr>
            ))}</tbody>
          </table>
        </Panel>
      )}
    </>
  )
}

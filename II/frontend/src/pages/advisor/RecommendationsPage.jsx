import { useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { addRecommendation, getAdvisees, getAdvisorRecommendations } from '../../services/advising.js'

function RecommendationForm({ advisees, types, onClose, onSaved }) {
  const [form, setForm] = useState({ student_id: advisees[0]?.student_id ?? '', recommendation_type: types[0].type, recommendation_text: '' })
  const [error, setError] = useState(null)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    try { await addRecommendation(form); await onSaved('Recommendation recorded. The student can see it on their Advising page.') } catch (err) { setError(err.message) }
  }
  return (
    <Dialog title="Record recommendation" onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        <Field as="select" label="Advisee" name="student_id" value={form.student_id} onChange={change}>{advisees.map((s) => <option key={s.student_id} value={s.student_id}>{s.student_number}, {s.full_name}</option>)}</Field>
        <Field as="select" label="Type" name="recommendation_type" value={form.recommendation_type} onChange={change}>{types.map((t) => <option key={t.type} value={t.type}>{t.label}</option>)}</Field>
        <Field as="textarea" label="Recommendation (the student will read this)" name="recommendation_text" rows="4" required value={form.recommendation_text} onChange={change} />
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">Save</Button></div>
      </form>
    </Dialog>
  )
}

export default function RecommendationsPage() {
  const recs = useAsync(getAdvisorRecommendations)
  const advisees = useAsync(getAdvisees)
  const [open, setOpen] = useState(false)
  const [notice, setNotice] = useState(null)
  if (recs.loading || advisees.loading) return <Loading label="Loading recommendations" />
  if (recs.error || advisees.error) return <LoadError error={recs.error || advisees.error} onRetry={() => { recs.reload(); advisees.reload() }} />
  const done = async (text) => { setOpen(false); await recs.reload(); setNotice(text) }
  const label = Object.fromEntries(recs.data.types.map((t) => [t.type, t.label]))
  return (
    <>
      <PageHead title="Recommendations" note="Guidance you have recorded for your advisees."
        action={advisees.data.length > 0 && <Button icon={Plus} onClick={() => setOpen(true)}>Add recommendation</Button>} />
      {notice && <Message tone="success">{notice}</Message>}
      <Panel>
        {recs.data.recommendations.length === 0 ? <p className="muted">No recommendations recorded yet.</p> : (
          <table className="table table--stack">
            <thead><tr><th>Date</th><th>Student</th><th>Type</th><th>Recommendation</th></tr></thead>
            <tbody>{recs.data.recommendations.map((r, i) => (
              <tr key={i}><td data-label="Date">{formatDate(r.created_at)}</td><td data-label="Student">{r.student_number}, {r.full_name}</td><td data-label="Type">{label[r.recommendation_type]}</td><td data-label="Recommendation">{r.recommendation_text}</td></tr>
            ))}</tbody>
          </table>
        )}
      </Panel>
      {open && <RecommendationForm advisees={advisees.data} types={recs.data.types} onClose={() => setOpen(false)} onSaved={done} />}
    </>
  )
}

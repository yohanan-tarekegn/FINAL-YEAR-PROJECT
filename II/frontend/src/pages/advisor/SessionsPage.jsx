import { useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel } from '../../components/ui.jsx'
import { formatDateTime } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { addSession, getAdvisees, getAdvisorSessions, updateSession } from '../../services/advising.js'

function SessionForm({ advisees, session, onClose, onSaved }) {
  const [form, setForm] = useState({ student_id: session?.student_id ?? advisees[0]?.student_id ?? '', session_datetime: session ? session.session_datetime.slice(0, 16) : '', summary: session?.summary ?? '' })
  const [error, setError] = useState(null)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    try {
      if (session) await updateSession(session.advising_session_id, { session_datetime: form.session_datetime, summary: form.summary })
      else await addSession(form)
      await onSaved(session ? 'Session updated.' : 'Session recorded.')
    } catch (err) { setError(err.message) }
  }
  return (
    <Dialog title={session ? 'Edit session' : 'Record advising session'} onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        {!session && <Field as="select" label="Advisee" name="student_id" value={form.student_id} onChange={change}>{advisees.map((s) => <option key={s.student_id} value={s.student_id}>{s.student_number}, {s.full_name}</option>)}</Field>}
        <Field label="Date and time (a planned session can be in the future)" name="session_datetime" type="datetime-local" required value={form.session_datetime} onChange={change} />
        <Field as="textarea" label="Summary (visible to you only)" name="summary" rows="4" value={form.summary} onChange={change} />
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">Save</Button></div>
      </form>
    </Dialog>
  )
}

export default function SessionsPage() {
  const sessions = useAsync(getAdvisorSessions)
  const advisees = useAsync(getAdvisees)
  const [form, setForm] = useState(null)
  const [notice, setNotice] = useState(null)
  if (sessions.loading || advisees.loading) return <Loading label="Loading sessions" />
  if (sessions.error || advisees.error) return <LoadError error={sessions.error || advisees.error} onRetry={() => { sessions.reload(); advisees.reload() }} />
  const done = async (text) => { setForm(null); await sessions.reload(); setNotice(text) }
  return (
    <>
      <PageHead title="Advising Sessions" note="Past and planned advising sessions. Summaries are your notes and are not shown to students."
        action={advisees.data.length > 0 && <Button icon={Plus} onClick={() => setForm({})}>Record session</Button>} />
      {notice && <Message tone="success">{notice}</Message>}
      <Panel>
        {sessions.data.length === 0 ? <p className="muted">No sessions recorded yet.</p> : (
          <table className="table table--stack">
            <thead><tr><th>When</th><th>Student</th><th>Summary</th><th>Recommendations</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>{sessions.data.map((s) => (
              <tr key={s.advising_session_id}><td data-label="When">{formatDateTime(s.session_datetime)}</td><td data-label="Student">{s.student_number}, {s.full_name}</td>
                <td data-label="Summary">{s.summary || <span className="muted">None</span>}</td><td data-label="Recommendations">{s.recommendations.length}</td>
                <td className="actions"><Button variant="quiet" size="sm" onClick={() => setForm(s)}>Edit</Button></td></tr>
            ))}</tbody>
          </table>
        )}
      </Panel>
      {form && <SessionForm advisees={advisees.data} session={form.advising_session_id ? form : null} onClose={() => setForm(null)} onSaved={done} />}
    </>
  )
}

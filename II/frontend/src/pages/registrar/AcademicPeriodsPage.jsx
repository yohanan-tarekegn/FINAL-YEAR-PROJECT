import { useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { closePeriod, createPeriod, editPeriod, getPeriods } from '../../services/registrar.js'

const TONE = { draft: 'neutral', published: 'good', closed: 'neutral' }

function PeriodForm({ period, onClose, onSaved }) {
  const [form, setForm] = useState({ academic_year: period?.academic_year ?? '', semester: period?.semester ?? 1,
    start_date: period?.start_date ?? '', end_date: period?.end_date ?? '', add_drop_deadline: period?.add_drop_deadline ?? '' })
  const [error, setError] = useState(null)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    try {
      if (period) await editPeriod(period.id, { start_date: form.start_date, end_date: form.end_date, add_drop_deadline: form.add_drop_deadline || null })
      else await createPeriod({ ...form, semester: Number(form.semester) })
      await onSaved(period ? 'Dates saved.' : 'Semester added as a draft.')
    } catch (err) { setError(err.details?.academic_year?.[0] ?? err.details?.non_field_errors?.[0] ?? err.message) }
  }
  return (
    <Dialog title={period ? `Change dates, ${period.label}` : 'Add semester'} onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        {!period && <>
          <Field label="Academic year" name="academic_year" required placeholder="2026/27" value={form.academic_year} onChange={change} />
          <Field as="select" label="Semester" name="semester" value={form.semester} onChange={change}>
            <option value="1">Semester 1</option><option value="2">Semester 2</option><option value="3">Semester 3</option>
          </Field>
        </>}
        <Field label="First day" name="start_date" type="date" required value={form.start_date} onChange={change} />
        <Field label="Last day" name="end_date" type="date" required value={form.end_date} onChange={change} />
        <Field label="Last day to add or drop a course" name="add_drop_deadline" type="date" required={!period} value={form.add_drop_deadline} onChange={change} />
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">Save</Button></div>
      </form>
    </Dialog>
  )
}

export default function AcademicPeriodsPage() {
  const { data, error, loading, reload } = useAsync(getPeriods)
  const [dialog, setDialog] = useState(null)
  const [notice, setNotice] = useState(null)
  const [problem, setProblem] = useState(null)
  if (loading) return <Loading label="Loading semesters" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const done = async (text) => { setDialog(null); setProblem(null); await reload(); setNotice(text) }
  const close = async (p) => { try { await closePeriod(p.id); await done(`${p.label} is closed.`) } catch (e) { setProblem(e.message) } }
  return (
    <>
      <PageHead title="Academic Periods" note="Semester dates and the last day to add or drop a course. Students see a semester only after you publish it."
        action={<Button icon={Plus} onClick={() => setDialog({})}>Add semester</Button>} />
      {notice && <Message tone="success">{notice}</Message>}
      {problem && <Message>{problem}</Message>}
      <Panel>
        {data.periods.length === 0 ? <p className="muted">No semesters yet. Add the first one.</p> : (
          <div className="table-scroll"><table className="table">
            <thead><tr><th>Semester</th><th>First day</th><th>Last day</th><th>Add or drop until</th><th>Status</th><th>Sessions and exams</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>{data.periods.map((p) => (
              <tr key={p.id}>
                <td><strong>{p.label}</strong></td><td>{formatDate(p.start_date)}</td><td>{formatDate(p.end_date)}</td><td>{p.add_drop_deadline ? formatDate(p.add_drop_deadline) : <span className="muted">Not entered</span>}</td>
                <td><Tag tone={TONE[p.status]}>{p.status}</Tag></td><td className="num">{p.event_count}</td>
                <td>
                  {p.status !== 'closed' && <Button variant="quiet" size="sm" onClick={() => setDialog({ period: p })}>Change dates</Button>}
                  {p.status === 'published' && <Button variant="quiet" size="sm" onClick={() => close(p)}>Close</Button>}
                </td>
              </tr>
            ))}</tbody>
          </table></div>
        )}
      </Panel>
      {dialog && <PeriodForm period={dialog.period} onClose={() => setDialog(null)} onSaved={done} />}
    </>
  )
}

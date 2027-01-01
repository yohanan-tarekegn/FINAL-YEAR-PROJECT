import { useCallback, useState } from 'react'
import { Plus } from 'lucide-react'
import UploadPanel from '../../components/UploadPanel.jsx'
import { Button, Field, LoadError, Loading, Message, PageHead, Pager, Panel } from '../../components/ui.jsx'
import { API_BASE } from '../../config/env.js'
import { useAsync } from '../../hooks/useAsync.js'
import { addEntryPoint, deleteEntryPoint, getEntryPoints, uploadEntryPoints } from '../../services/registrar.js'

const STAGE = { 1: 'Field', 2: 'Pre-Engineering department' }
const BLANK = { option: '', entry_year: new Date().getFullYear() - 1, points: '', maximum_points: '', measurement: 'Grade 12 total' }

// SUC-018: the registrar provides the lowest points accepted in earlier years. Nothing is invented; an empty list means none were provided yet.
export default function EntryPointsPage() {
  const [page, setPage] = useState(1)
  const [filter, setFilter] = useState('')
  const load = useCallback(() => getEntryPoints(filter, page), [filter, page])
  const { data, error, loading, reload } = useAsync(load)
  const [form, setForm] = useState(BLANK)
  const [notice, setNotice] = useState(null)
  const [problem, setProblem] = useState(null)
  if (loading) return <Loading label="Loading entry points" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault(); setProblem(null); setNotice(null)
    const option = data.options.find((o) => o.id === form.option)
    try {
      await addEntryPoint({ stage: option.stage, option: option.name, entry_year: form.entry_year, points: form.points, maximum_points: form.maximum_points, measurement: form.measurement })
      setNotice('Stored.'); setForm((f) => ({ ...f, points: '' })); await reload()
    } catch (err) { setProblem(err.message) }
  }
  const remove = async (id) => { try { await deleteEntryPoint(id); setNotice('Deleted.'); await reload() } catch (err) { setProblem(err.message) } }
  return (
    <>
      <PageHead title="Past Entry Points" note="The lowest points accepted in earlier years for each field and Pre-Engineering department. Selection advice uses them to give an estimate, not a promise of admission." />
      {notice && <Message tone="success">{notice}</Message>}
      {problem && <Message>{problem}</Message>}
      <Panel title="Add an entry point" note="Write the maximum possible points and how the points were measured. Years measured in different ways are never compared.">
        {data.options.length === 0 ? <p className="muted">No fields or departments are loaded yet.</p> : (
          <form onSubmit={submit} className="form-row">
            <Field as="select" label="Field or department" required name="option" value={form.option} onChange={change}>
              <option value="">Choose…</option>{data.options.map((o) => <option key={o.id} value={o.id}>{STAGE[o.stage]}: {o.name}</option>)}
            </Field>
            <Field label="Year" name="entry_year" type="number" required min="2000" max="2100" value={form.entry_year} onChange={change} />
            <Field label="Lowest points accepted" name="points" type="number" step="0.01" min="0" required value={form.points} onChange={change} />
            <Field label="Maximum points" name="maximum_points" type="number" step="0.01" min="0" required value={form.maximum_points} onChange={change} />
            <Field label="Measured as" name="measurement" required maxLength={40} value={form.measurement} onChange={change} />
            <Button type="submit" icon={Plus}>Add</Button>
          </form>
        )}
      </Panel>
      <UploadPanel title="Upload a file" note="A file with any error stores nothing; every problem is listed with its row." templateHref={`${API_BASE}/registrar/entry-points-template/`}
        send={uploadEntryPoints} confirmLabel="Store all rows"
        columns={[['option', 'Field or department'], ['entry_year', 'Year'], ['points', 'Points'], ['maximum_points', 'Maximum'], ['measurement', 'Measured as']]}
        onDone={async (out) => { setNotice(`${out.count} row(s) stored.`); await reload() }} />
      <Panel title="Stored entry points" action={
        <Field as="select" label="Show" value={filter} onChange={(e) => { setPage(1); setFilter(e.target.value) }}>
          <option value="">All</option>{data.options.map((o) => <option key={o.id} value={o.id}>{o.name}</option>)}
        </Field>}>
        {data.entry_points.length === 0 ? <p className="muted">None provided yet. Selection advice then shows no entry estimate.</p> : (
          <div className="table-scroll"><table className="table">
            <thead><tr><th>Field or department</th><th className="num">Year</th><th className="num">Points</th><th className="num">Maximum</th><th>Measured as</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>{data.entry_points.map((e) => (
              <tr key={e.id}><td><strong>{e.option.name}</strong> <span className="sub" style={{ display: 'inline' }}>({STAGE[e.option.stage]})</span></td><td className="num">{e.entry_year}</td>
                <td className="num">{e.points}</td><td className="num">{e.maximum_points}</td><td>{e.measurement}</td>
                <td><Button variant="quiet" size="sm" onClick={() => remove(e.id)}>Delete</Button></td></tr>
            ))}</tbody>
          </table></div>
        )}
        <Pager paging={data.paging} onPage={setPage} />
      </Panel>
    </>
  )
}

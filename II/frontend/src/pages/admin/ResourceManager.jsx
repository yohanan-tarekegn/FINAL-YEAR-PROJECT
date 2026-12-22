import { useCallback, useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Dialog, Field, LoadError, Loading, Message, Panel } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import './admin.css'

export const opt = (rows, id, label) => rows.map((r) => ({ value: r[id], label: label(r) }))

/** A table with add, edit and delete dialogs driven by a resource description. `api` supplies list, save and remove. */
export default function ResourceManager({ resource, lookups, refreshLookups, api }) {
  const [filterValue, setFilterValue] = useState('')
  const load = useCallback(
    () => api.list(resource.key, resource.filter && filterValue ? `?${resource.filter.param}=${filterValue}` : ''),
    [resource, filterValue, api])
  const { data, error, loading, reload } = useAsync(load)
  const [editing, setEditing] = useState(null)
  const [removing, setRemoving] = useState(null)
  const [notice, setNotice] = useState(null)
  const done = async (text) => { setEditing(null); setRemoving(null); await Promise.all([reload(), refreshLookups()]); setNotice(text) }

  return (
    <Panel>
      <div className="panel-tools">
        {resource.filter ? (
          <label className="date-filter">Show
            <select aria-label={`Filter ${resource.label}`} value={filterValue} onChange={(e) => setFilterValue(e.target.value)}>
              <option value="">All</option>
              {opt(lookups[resource.filter.lookup], resource.filter.id, resource.filter.label).map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
            </select>
          </label>
        ) : <span />}
        <Button icon={Plus} onClick={() => setEditing({ initialFilter: filterValue })}>Add {resource.noun}</Button>
      </div>
      {notice && <Message tone="success" action={<Button variant="quiet" size="sm" onClick={() => setNotice(null)}>Dismiss</Button>}>{notice}</Message>}
      {error ? <LoadError error={error} onRetry={reload} /> : loading ? <Loading /> : data.length === 0 ? (
        <p className="muted">No {resource.label.toLowerCase()} yet.</p>
      ) : (
        <table className="table table--stack">
          <thead><tr>{resource.columns.map(([, label]) => <th key={label}>{label}</th>)}<th><span className="sr-only">Actions</span></th></tr></thead>
          <tbody>
            {data.map((row) => (
              <tr key={row[resource.idKey]}>
                {resource.columns.map(([key, label, render]) => <td key={key} data-label={label}>{render ? render(row[key]) : (row[key] ?? <span className="muted">None</span>)}</td>)}
                <td className="actions">
                  <Button variant="quiet" size="sm" onClick={() => setEditing(row)}>Edit</Button>
                  <Button variant="quiet" size="sm" onClick={() => setRemoving(row)}>Delete</Button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
      {editing && <RecordForm api={api} resource={resource} lookups={lookups} record={editing} onClose={() => setEditing(null)} onSaved={done} />}
      {removing && <RemoveConfirm api={api} resource={resource} record={removing} onClose={() => setRemoving(null)} onDone={done} />}
    </Panel>
  )
}

function RecordForm({ api, resource, lookups, record, onClose, onSaved }) {
  const id = record[resource.idKey]
  const initial = () => Object.fromEntries(resource.fields.map((f) => {
    const preset = f.name === resource.filter?.param && record.initialFilter ? record.initialFilter : undefined
    const stored = f.type === 'datetime-local' && record[f.name]
      ? new Date(new Date(record[f.name]).getTime() - new Date(record[f.name]).getTimezoneOffset() * 60000).toISOString().slice(0, 16) : record[f.name]
    return [f.name, stored ?? preset ?? f.initial ?? (f.type === 'checkbox' ? false : '')]
  }))
  const [form, setForm] = useState(initial)
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.type === 'checkbox' ? e.target.checked : e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    setBusy(true)
    setError(null)
    const body = Object.fromEntries(resource.fields.map((f) => {
      const v = f.type === 'datetime-local' && form[f.name] ? new Date(form[f.name]).toISOString() : form[f.name]
      return [f.name, f.type === 'checkbox' ? v : v === '' ? (f.required ? '' : null) : f.type === 'number' && f.name.startsWith('recommended') ? Number(v) : v]
    }))
    try {
      await api.save(resource.key, id, body)
      await onSaved(id ? 'Changes saved.' : `${resource.noun[0].toUpperCase()}${resource.noun.slice(1)} added.`)
    } catch (err) { setError(err.message); setBusy(false) }
  }
  return (
    <Dialog title={`${id ? 'Edit' : 'Add'} ${resource.noun}`} onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        {resource.fields.map((f) => {
          const common = { key: f.name, label: f.label, name: f.name, required: f.required, onChange: change }
          if (f.type === 'checkbox') return <Field {...common} type="checkbox" checked={form[f.name]} />
          if (f.type === 'select') {
            const options = f.fixed ? f.fixed.map(([value, label]) => ({ value, label })) : f.options(lookups)
            return <Field {...common} as="select" value={form[f.name]}>{!f.required || !form[f.name] ? <option value="">{f.required ? 'Choose…' : 'None'}</option> : null}{options.map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}</Field>
          }
          return <Field {...common} as={f.as} type={f.as ? undefined : f.type} step={f.step} min={f.min} value={form[f.name]} />
        })}
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit" disabled={busy}>{id ? 'Save changes' : `Add ${resource.noun}`}</Button></div>
      </form>
    </Dialog>
  )
}

function RemoveConfirm({ api, resource, record, onClose, onDone }) {
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)
  const run = async () => {
    setBusy(true)
    try { await api.remove(resource.key, record[resource.idKey]); await onDone(`${resource.noun[0].toUpperCase()}${resource.noun.slice(1)} deleted.`) } catch (e) { setError(e.message); setBusy(false) }
  }
  return (
    <Dialog title={`Delete this ${resource.noun}?`} onClose={onClose}>
      {error && <Message>{error}</Message>}
      <p>Records that other records depend on cannot be deleted. Deactivate or close them instead.</p>
      <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button variant="danger" disabled={busy} onClick={run}>Delete</Button></div>
    </Dialog>
  )
}

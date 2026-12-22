import { useState } from 'react'
import { Button, Field, LoadError, Loading, Message, PageHead, Panel } from '../../components/ui.jsx'
import { formatDateTime } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getConfiguration, saveSetting } from '../../services/adminSystem.js'
import './admin.css'

function Setting({ setting, onSaved }) {
  const [value, setValue] = useState(setting.value ?? '')
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)
  const run = async (next, text) => {
    setBusy(true)
    setError(null)
    try { await saveSetting(setting.key, next); await onSaved(text) } catch (e) { setError(e.message) } finally { setBusy(false) }
  }
  return (
    <Panel title={setting.label}>
      <p>{setting.description}</p>
      {error && <Message>{error}</Message>}
      <form className="setting" onSubmit={(e) => { e.preventDefault(); run(value, `${setting.label} saved.`) }}>
        <Field label={setting.kind === 'departments' ? 'Department codes' : 'Value'} name={setting.key} value={value} onChange={(e) => setValue(e.target.value)} hint={setting.value === null ? 'Not set.' : undefined} />
        <Button type="submit" disabled={busy}>Save</Button>
        <Button variant="outline" disabled={busy || setting.value === null} onClick={() => run(null, `${setting.label} cleared.`)}>Clear</Button>
      </form>
      {setting.updated_at && <p className="muted">Last changed by {setting.updated_by ?? 'the system'} on {formatDateTime(setting.updated_at)}.</p>}
    </Panel>
  )
}

export default function ConfigurationPage() {
  const { data, error, loading, reload } = useAsync(getConfiguration)
  const [notice, setNotice] = useState(null)
  if (loading) return <Loading label="Loading settings" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="System Configuration" note="Controlled, non-secret settings. Every change is recorded in the audit log." />
      {notice && <Message tone="success">{notice}</Message>}
      <div className="role-cards">
        {data.settings.map((s) => <Setting key={`${s.key}-${s.updated_at}`} setting={s} onSaved={async (text) => { await reload(); setNotice(text) }} />)}
      </div>
    </>
  )
}

import { useState } from 'react'
import { Button, Field, LoadError, Loading, Message, PageHead, Panel } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getImportFormats, runImport } from '../../services/adminSystem.js'
import './admin.css'

const LABELS = { registrations: 'Course registrations', results: 'Final course results', summaries: 'Semester summaries' }

export default function ImportPage() {
  const { data, error, loading, reload } = useAsync(getImportFormats)
  const [kind, setKind] = useState('registrations')
  const [file, setFile] = useState(null)
  const [report, setReport] = useState(null)
  const [problem, setProblem] = useState(null)
  const [busy, setBusy] = useState(false)
  if (loading) return <Loading label="Loading import formats" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const format = data.kinds.find((k) => k.kind === kind)

  const run = async (commit) => {
    setBusy(true); setProblem(null); setReport(null)
    try {
      const content = await file.text()
      setReport({ ...(await runImport(kind, file.name, content, commit)), committed: commit })
    } catch (e) { setProblem(e.message) } finally { setBusy(false) }
  }
  const pick = (e) => { setFile(e.target.files[0] ?? null); setReport(null); setProblem(null) }

  return (
    <>
      <PageHead title="Data Import" note="Load approved academic records from a CSV file. Check the file first; nothing is saved until you import. Existing records are never changed or replaced." />
      <Panel title="Choose a file">
        <Field as="select" label="What does the file contain?" name="kind" value={kind} onChange={(e) => { setKind(e.target.value); setReport(null) }}>
          {data.kinds.map((k) => <option key={k.kind} value={k.kind}>{LABELS[k.kind]}</option>)}
        </Field>
        <p className="muted">Required columns: <code>{format.required.join(', ')}</code>. Optional: <code>{format.optional.join(', ') || 'none'}</code>.</p>
        <Field label="CSV file" name="file" type="file" accept=".csv,text/csv" onChange={pick} />
        {problem && <Message>{problem}</Message>}
        <div className="dialog__actions">
          <Button variant="outline" disabled={!file || busy} onClick={() => run(false)}>Check file</Button>
          <Button disabled={!file || busy} onClick={() => run(true)}>Import valid rows</Button>
        </div>
      </Panel>
      {report && (
        <Panel title={report.committed ? 'Import result' : 'Check result (nothing saved)'}>
          <Message tone={report.rejected_count ? 'info' : 'success'}>
            {report.accepted} of {report.total} rows {report.committed ? (report.saved ? 'imported' : 'imported (none saved)') : 'are valid'}; {report.rejected_count} rejected.
          </Message>
          {report.rejected_count > 0 && (
            <table className="table table--stack">
              <thead><tr><th>Line</th><th>Student</th><th>Reason</th></tr></thead>
              <tbody>{report.rejected.map((r) => <tr key={r.line}><td data-label="Line">{r.line}</td><td data-label="Student">{r.student_number || ''}</td><td data-label="Reason">{r.reason}</td></tr>)}</tbody>
            </table>
          )}
          {report.rejected_count > report.rejected.length && <p className="muted">Showing the first {report.rejected.length} rejected rows.</p>}
        </Panel>
      )}
    </>
  )
}

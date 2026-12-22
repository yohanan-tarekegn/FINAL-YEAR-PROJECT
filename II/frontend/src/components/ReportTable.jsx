import { useCallback, useState } from 'react'
import { Download } from 'lucide-react'
import { Button, Field, LoadError, Loading, Message, Panel } from './ui.jsx'
import { useAsync } from '../hooks/useAsync.js'
import { downloadReport } from '../services/reports.js'

/** Shows one aggregated report with its filters and a CSV export. `filters` are [name, label, options] triples. */
export default function ReportTable({ fetchReport, path, name, filters = [], children }) {
  const [params, setParams] = useState({})
  const [exportError, setExportError] = useState(null)
  const load = useCallback(() => fetchReport(params), [fetchReport, params])
  const { data, error, loading, reload } = useAsync(load)
  const set = (e) => setParams((p) => ({ ...p, [e.target.name]: e.target.value }))
  const exportCsv = async () => {
    setExportError(null)
    try { await downloadReport(path, params, name) } catch (e) { setExportError(e.message) }
  }
  return (
    <Panel title={data?.title}>
      <div className="panel-tools">
        <div className="filters">
          {filters.map(([key, label, options]) => (
            <Field key={key} as="select" label={label} name={key} value={params[key] ?? ''} onChange={set}>
              <option value="">All</option>{options.map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
            </Field>
          ))}
        </div>
        <Button variant="outline" icon={Download} onClick={exportCsv} disabled={!data}>Export CSV</Button>
      </div>
      {exportError && <Message>{exportError}</Message>}
      {error ? <LoadError error={error} onRetry={reload} /> : loading ? <Loading label="Preparing report" /> : (
        <>
          {data.note && <Message tone="info">{data.note}</Message>}
          {data.rows.length === 0 ? <p className="muted">No matching records.</p> : (
            <table className="table table--stack">
              <thead><tr>{data.columns.map((c) => <th key={c}>{c}</th>)}</tr></thead>
              <tbody>{data.rows.map((r, i) => <tr key={i}>{r.map((v, j) => <td key={j} data-label={data.columns[j]}>{v ?? <span className="muted">Not available</span>}</td>)}</tr>)}</tbody>
            </table>
          )}
          {children?.(data)}
        </>
      )}
    </Panel>
  )
}

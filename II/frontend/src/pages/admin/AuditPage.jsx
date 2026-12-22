import { useCallback, useState } from 'react'
import { ChevronLeft, ChevronRight } from 'lucide-react'
import { Button, LoadError, Loading, PageHead, Panel } from '../../components/ui.jsx'
import { formatDateTime } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getAudit } from '../../services/adminSystem.js'
import './admin.css'

export default function AuditPage() {
  const [filters, setFilters] = useState({ action: '', actor: '', date_from: '', date_to: '' })
  const [page, setPage] = useState(1)
  const load = useCallback(() => {
    const q = new URLSearchParams({ page, ...Object.fromEntries(Object.entries(filters).filter(([, v]) => v)) })
    return getAudit(`?${q}`)
  }, [filters, page])
  const { data, error, loading, reload } = useAsync(load)
  const change = (e) => { setFilters((f) => ({ ...f, [e.target.name]: e.target.value })); setPage(1) }
  if (error) return <LoadError error={error} onRetry={reload} />
  const pages = data ? Math.max(1, Math.ceil(data.count / data.page_size)) : 1

  return (
    <>
      <PageHead title="Audit Logs" note="A protected, read-only record of important actions. Entries cannot be changed or deleted." />
      <Panel>
        <div className="filters" role="search">
          <select name="action" aria-label="Action" value={filters.action} onChange={change}>
            <option value="">All actions</option>
            {data?.actions.map((a) => <option key={a.action} value={a.action}>{a.label}</option>)}
          </select>
          <input name="actor" aria-label="Username" placeholder="Username" value={filters.actor} onChange={change} />
          <label className="date-filter">From <input type="date" name="date_from" value={filters.date_from} onChange={change} /></label>
          <label className="date-filter">To <input type="date" name="date_to" value={filters.date_to} onChange={change} /></label>
        </div>
        {loading && !data ? <Loading label="Loading audit logs" /> : data.results.length === 0 ? (
          <div className="empty empty--flat"><h2>No matching records</h2><p>Change the filters to see more.</p><Button variant="outline" onClick={() => setFilters({ action: '', actor: '', date_from: '', date_to: '' })}>Clear filters</Button></div>
        ) : (
          <table className="table table--stack">
            <thead><tr><th>Time</th><th>User</th><th>Action</th><th>Record</th><th>Details</th></tr></thead>
            <tbody>
              {data.results.map((r) => (
                <tr key={r.audit_log_id}>
                  <td data-label="Time">{formatDateTime(r.occurred_at)}</td><td data-label="User">{r.actor}</td>
                  <td data-label="Action">{r.action_label}</td><td data-label="Record">{r.record}</td>
                  <td data-label="Details" className="muted">{r.context_summary ? Object.entries(r.context_summary).map(([k, v]) => `${k}: ${Array.isArray(v) ? v.join(', ') : v ?? 'none'}`).join('; ') : ''}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
        {data && (
          <footer className="pager">
            <span>{data.count} {data.count === 1 ? 'entry' : 'entries'}</span>
            <div><button type="button" className="icon-btn" aria-label="Previous page" disabled={page === 1} onClick={() => setPage(page - 1)}><ChevronLeft size={20} /></button><span>Page {page} of {pages}</span><button type="button" className="icon-btn" aria-label="Next page" disabled={page >= pages} onClick={() => setPage(page + 1)}><ChevronRight size={20} /></button></div>
          </footer>
        )}
      </Panel>
    </>
  )
}

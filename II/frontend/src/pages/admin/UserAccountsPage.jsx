import { useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { ChevronLeft, ChevronRight, Search, UserPlus } from 'lucide-react'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDateTime } from '../../config/format.js'
import { WORKSPACES, workspaceFor } from '../../config/navigation.js'
import { useAuth } from '../../context/AuthContext.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getAccountsOverview, saveAccount, sendResetLink, setAccountStatus } from '../../services/admin.js'
import './admin.css'

const PAGE_SIZE = 8
const STATUS = {
  active: { label: 'Active', tone: 'good' },
  suspended: { label: 'Suspended', tone: 'warning' },
  deactivated: { label: 'Deactivated', tone: 'neutral' },
  locked: { label: 'Locked', tone: 'danger' },
}

export default function UserAccountsPage() {
  const { user } = useAuth()
  const { data, error, loading, reload } = useAsync(getAccountsOverview)
  const [filters, setFilters] = useState({ search: '', role: '', status: '' })
  const [page, setPage] = useState(1)
  const [editing, setEditing] = useState(null)
  const [confirming, setConfirming] = useState(null)
  const [notice, setNotice] = useState(null)

  const rows = useMemo(() => {
    const q = filters.search.trim().toLowerCase()
    return (data?.accounts ?? []).filter((a) =>
      (!q || a.full_name.toLowerCase().includes(q) || a.username.toLowerCase().includes(q)) &&
      (!filters.role || a.role === filters.role) &&
      (!filters.status || a.account_status === filters.status))
  }, [data, filters])

  if (loading) return <Loading label="Loading accounts" />
  if (error) return <LoadError error={error} onRetry={reload} />

  const pages = Math.max(1, Math.ceil(rows.length / PAGE_SIZE))
  const current = Math.min(page, pages)
  const shown = rows.slice((current - 1) * PAGE_SIZE, current * PAGE_SIZE)
  const filter = (e) => { setFilters((f) => ({ ...f, [e.target.name]: e.target.value })); setPage(1) }
  const finish = async (text) => { setEditing(null); setConfirming(null); await reload(); setNotice(text) }

  return (
    <>
      <PageHead title="User accounts" note="Administrators manage access. They cannot change grades or placement decisions." action={<Button icon={UserPlus} onClick={() => setEditing({})}>Add account</Button>} />
      {notice && <Message tone="success" action={<Button variant="quiet" size="sm" onClick={() => setNotice(null)}>Dismiss</Button>}>{notice}</Message>}

      <ul className="role-strip" aria-label="Accounts by role">
        {WORKSPACES.map((w) => {
          const on = filters.role === w.role
          return <li key={w.role}><button type="button" aria-pressed={on} onClick={() => { setFilters((f) => ({ ...f, role: on ? '' : w.role })); setPage(1) }}><strong>{data.accounts.filter((a) => a.role === w.role).length}</strong>{w.plural}</button></li>
        })}
      </ul>

      <Panel>
        <div className="filters" role="search">
          <label className="search"><Search size={18} aria-hidden="true" /><input type="search" name="search" aria-label="Search by name or username" placeholder="Search by name or username" value={filters.search} onChange={filter} /></label>
          <select name="role" aria-label="Role" value={filters.role} onChange={filter}><option value="">All roles</option>{WORKSPACES.map((w) => <option key={w.role} value={w.role}>{w.label}</option>)}</select>
          <select name="status" aria-label="Status" value={filters.status} onChange={filter}><option value="">All statuses</option>{Object.entries(STATUS).map(([k, s]) => <option key={k} value={k}>{s.label}</option>)}</select>
        </div>

        {shown.length === 0 ? (
          <div className="empty empty--flat"><h2>No accounts match</h2><p>Change the search or clear the filters.</p><Button variant="outline" onClick={() => setFilters({ search: '', role: '', status: '' })}>Clear filters</Button></div>
        ) : (
          <table className="table table--stack accounts">
            <thead><tr><th>Name</th><th>Role</th><th>Department</th><th>Status</th><th>Last login</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>
              {shown.map((a) => (
                <tr key={a.user_id}>
                  <td data-label="Name"><div><strong>{a.full_name}</strong><span className="sub">{a.username}</span></div></td>
                  <td data-label="Role">{workspaceFor(a.role).label}</td>
                  <td data-label="Department">{a.department ?? <span className="muted">University-wide</span>}</td>
                  <td data-label="Status"><Tag tone={STATUS[a.account_status].tone}>{STATUS[a.account_status].label}</Tag></td>
                  <td data-label="Last login">{a.last_login ? formatDateTime(a.last_login) : <span className="muted">Never</span>}</td>
                  <td className="actions">
                    <Button variant="quiet" size="sm" aria-label={`Edit ${a.full_name}`} onClick={() => setEditing(a)}>Edit</Button>
                    <Button variant="quiet" size="sm" aria-label={`Send password reset link to ${a.full_name}`} disabled={a.account_status !== 'active'} onClick={async () => { try { setNotice((await sendResetLink(a)).detail) } catch (e) { setNotice(e.message) } }}>Reset link</Button>
                    <Button variant="quiet" size="sm" aria-label={`${a.account_status === 'active' ? 'Suspend' : 'Activate'} ${a.full_name}`} disabled={a.username === user.username} onClick={() => setConfirming(a)}>{a.account_status === 'active' ? 'Suspend' : 'Activate'}</Button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}

        <footer className="pager">
          <span>{rows.length} {rows.length === 1 ? 'account' : 'accounts'}</span>
          <div><button type="button" className="icon-btn" aria-label="Previous page" disabled={current === 1} onClick={() => setPage(current - 1)}><ChevronLeft size={20} /></button><span>Page {current} of {pages}</span><button type="button" className="icon-btn" aria-label="Next page" disabled={current === pages} onClick={() => setPage(current + 1)}><ChevronRight size={20} /></button></div>
        </footer>
      </Panel>

      <div className="admin-low">
        <Panel title="Recent actions" action={<Link to="/admin/audit">Audit logs</Link>}>
          <table className="table table--compact table--stack">
            <thead><tr><th>Time</th><th>User</th><th>Action</th><th>Record</th></tr></thead>
            <tbody>{data.audit.map((l) => <tr key={l.audit_log_id}><td data-label="Time">{formatDateTime(l.occurred_at)}</td><td data-label="User">{l.actor}</td><td data-label="Action">{l.action}</td><td data-label="Record">{l.record}</td></tr>)}</tbody>
          </table>
        </Panel>
        <Panel title="Last data import" action={<Link to="/admin/import">Import data</Link>}>
          {data.last_import ? (
            <>
              <p className="import-file">{data.last_import.file_name}<span className="sub">{formatDateTime(data.last_import.imported_at)}</span></p>
              <dl className="import-counts"><div><dt>Accepted rows</dt><dd>{data.last_import.accepted}</dd></div><div><dt>Rejected rows</dt><dd>{data.last_import.rejected}</dd></div></dl>
            </>
          ) : <p className="muted">No data has been imported yet.</p>}
        </Panel>
      </div>

      {editing && <AccountForm account={editing} departments={data.departments} programmes={data.programmes} curriculumVersions={data.curriculum_versions ?? []} onClose={() => setEditing(null)} onSaved={finish} />}
      {confirming && <StatusConfirm account={confirming} onClose={() => setConfirming(null)} onDone={finish} />}
    </>
  )
}

const NEEDS_DEPARTMENT = ['lecturer', 'advisor', 'head']
const kindOf = (role) => (role === 'student' ? 'student' : 'staff')

function AccountForm({ account, departments, programmes, curriculumVersions, onClose, onSaved }) {
  const isNew = !account.user_id
  const [form, setForm] = useState({
    full_name: account.full_name ?? '', username: account.username ?? '', email: account.email ?? '',
    role: account.role ?? 'student', department_code: account.department_code ?? departments[0]?.code ?? '',
    programme_code: account.programme_code ?? '', student_number: account.student_number ?? '',
    admission_year: account.admission_year ?? '', curriculum_version_id: account.curriculum_version_id ?? '', staff_number: account.staff_number ?? '', password: '',
  })
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const isStudent = form.role === 'student'
  const needsDept = NEEDS_DEPARTMENT.includes(form.role)
  const deptProgrammes = programmes.filter((p) => p.department_code === form.department_code)
  const roles = isNew ? WORKSPACES : WORKSPACES.filter((w) => kindOf(w.role) === kindOf(account.role)) // student and staff roles cannot be switched
  const programme = deptProgrammes.some((p) => p.code === form.programme_code) ? form.programme_code : deptProgrammes[0]?.code ?? ''

  const submit = async (e) => {
    e.preventDefault()
    setBusy(true)
    setError(null)
    const payload = { user_id: account.user_id, full_name: form.full_name.trim(), username: form.username.trim(), email: form.email.trim(), role: form.role }
    if (isStudent) Object.assign(payload, { programme_code: programme, student_number: form.student_number.trim(), admission_year: Number(form.admission_year), curriculum_version_id: form.curriculum_version_id || null })
    else Object.assign(payload, { staff_number: form.staff_number.trim(), department_code: needsDept ? form.department_code : null })
    if (isNew) payload.password = form.password
    try {
      await saveAccount(payload)
      await onSaved(isNew ? `Account added for ${form.full_name}.` : `Changes saved for ${form.full_name}.`)
    } catch (err) { setError(err.message); setBusy(false) }
  }
  return (
    <Dialog title={isNew ? 'Add account' : 'Edit account'} onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        <Field label="Full name" name="full_name" required value={form.full_name} onChange={change} />
        <Field label="Username" name="username" required readOnly={!isNew} hint={isNew ? undefined : 'A username cannot be changed.'} value={form.username} onChange={change} />
        <Field label="Email" name="email" type="email" required value={form.email} onChange={change} />
        <Field as="select" label="Role" name="role" value={form.role} onChange={change}>{roles.map((w) => <option key={w.role} value={w.role}>{w.label}</option>)}</Field>
        {(isStudent || needsDept) && <Field as="select" label="Department" name="department_code" value={form.department_code} onChange={change}>{departments.map((d) => <option key={d.code} value={d.code}>{d.name}</option>)}</Field>}
        {isStudent ? (
          <>
            <Field as="select" label="Programme" name="programme_code" required value={programme} onChange={change}>{deptProgrammes.map((p) => <option key={p.code} value={p.code}>{p.name}</option>)}</Field>
            <Field label="Student number" name="student_number" required value={form.student_number} onChange={change} />
            <Field as="select" label="Curriculum version" name="curriculum_version_id" hint="Leave empty until the curriculum is verified." value={form.curriculum_version_id} onChange={change}><option value="">Not assigned</option>{curriculumVersions.filter((v) => v.programme_code === programme).map((v) => <option key={v.id} value={v.id}>{v.name}</option>)}</Field>
            <Field label="Admission year" name="admission_year" type="number" required min="1990" value={form.admission_year} onChange={change} />
          </>
        ) : <Field label="Staff number" name="staff_number" required value={form.staff_number} onChange={change} />}
        {isNew && <Field label="Temporary password" name="password" type="password" autoComplete="new-password" required minLength={8} hint="Share it with the user privately. It is not shown again." value={form.password} onChange={change} />}
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit" disabled={busy}>{isNew ? 'Add account' : 'Save changes'}</Button></div>
      </form>
    </Dialog>
  )
}

function StatusConfirm({ account, onClose, onDone }) {
  const suspend = account.account_status === 'active'
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)
  const run = async () => {
    setBusy(true)
    try {
      await setAccountStatus(account, suspend ? 'suspended' : 'active')
      await onDone(`${account.full_name} is now ${suspend ? 'suspended' : 'active'}.`)
    } catch (e) { setError(e.message); setBusy(false) }
  }
  return (
    <Dialog title={`${suspend ? 'Suspend' : 'Activate'} ${account.full_name}?`} onClose={onClose}>
      {error && <Message>{error}</Message>}
      <p>{suspend ? 'They will not be able to log in until the account is activated again. Their records stay unchanged.' : 'They will be able to log in again with their current role.'}</p>
      <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button variant={suspend ? 'danger' : 'primary'} disabled={busy} onClick={run}>{suspend ? 'Suspend account' : 'Activate account'}</Button></div>
    </Dialog>
  )
}

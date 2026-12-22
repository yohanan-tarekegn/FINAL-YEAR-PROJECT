import { LoadError, Loading, PageHead, Panel } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getRoles } from '../../services/adminSystem.js'
import './admin.css'

export default function RolesPage() {
  const { data, error, loading, reload } = useAsync(getRoles)
  if (loading) return <Loading label="Loading roles" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Roles and Permissions" note="What each role can do. Permissions are built into the system and are checked by the server on every request, so they cannot be edited here." />
      <div className="role-cards">
        {data.roles.map((r) => (
          <Panel key={r.role_name} title={r.label}>
            <p>{r.permitted_operations}</p>
            <p className="role-count"><b>{r.active_accounts}</b> active of {r.accounts} accounts</p>
          </Panel>
        ))}
      </div>
    </>
  )
}

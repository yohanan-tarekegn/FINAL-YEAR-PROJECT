import { useCallback, useState } from 'react'
import { LoadError, Loading, PageHead } from '../../components/ui.jsx'
import ReportTable from '../../components/ReportTable.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { listPlacement } from '../../services/placement.js'
import { getPlacementReport } from '../../services/reports.js'

const KINDS = [['cycles', 'Cycle summary'], ['fields', 'Field preferences']]

function One({ kind, cycles }) {
  const fetchReport = useCallback((params) => getPlacementReport(kind, params), [kind])
  return <ReportTable fetchReport={fetchReport} path={`/placement/reports/${kind}/`} name={`placement-${kind}`}
    filters={[['cycle', 'Cycle', cycles.map((c) => ({ id: c.placement_cycle_id, label: `${c.cycle_name} (${c.academic_year})` }))]]} />
}

export default function PlacementReportsPage() {
  const { data, error, loading, reload } = useAsync(useCallback(() => listPlacement('cycles'), []))
  const [kind, setKind] = useState('cycles')
  if (loading) return <Loading />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Reports" note="Aggregated placement reports. System advice and official decisions are counted separately, and no student is named." />
      <div className="tabs" role="tablist">{KINDS.map(([k, l]) => <button key={k} type="button" role="tab" aria-selected={k === kind} onClick={() => setKind(k)}>{l}</button>)}</div>
      <One key={kind} kind={kind} cycles={data} />
    </>
  )
}

import { useCallback, useState } from 'react'
import { LoadError, Loading, PageHead } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getWorkload } from '../../services/studentTools.js'
import WorkloadView from '../WorkloadView.jsx'

export default function WorkloadPage() {
  const [period, setPeriod] = useState('')
  const { data, error, loading, reload } = useAsync(useCallback(() => getWorkload(period), [period]))
  return (
    <>
      <PageHead title="Workload" note="Credit load, deadlines, and schedule conflicts, with the reason for each warning." />
      {loading && !data ? <Loading label="Loading workload" /> : error ? <LoadError error={error} onRetry={reload} /> : <WorkloadView data={data} period={period} onPeriod={setPeriod} />}
    </>
  )
}

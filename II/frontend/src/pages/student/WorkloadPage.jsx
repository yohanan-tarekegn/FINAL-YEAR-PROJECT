import { useCallback, useState } from 'react'
import { Button, LoadError, Loading, Message, PageHead } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getWorkload, saveWorkload } from '../../services/studentTools.js'
import WorkloadView from '../WorkloadView.jsx'

export default function WorkloadPage() {
  const [period, setPeriod] = useState('')
  const [notice, setNotice] = useState(null)
  const { data, error, loading, reload } = useAsync(useCallback(() => getWorkload(period), [period]))
  const save = async () => {
    try { await saveWorkload(period || data.period.id); setNotice({ tone: 'success', text: 'This analysis was saved.' }) } catch (e) { setNotice({ tone: 'error', text: e.message }) }
  }
  return (
    <>
      <PageHead title="Workload" note="Credit load, deadlines, and schedule conflicts, with the reason for each warning. It uses the published schedule and the dates you entered."
        action={data?.period && <Button variant="outline" onClick={save}>Save this analysis</Button>} />
      {notice && <Message tone={notice.tone}>{notice.text}</Message>}
      {loading && !data ? <Loading label="Loading workload" /> : error ? <LoadError error={error} onRetry={reload} /> : <WorkloadView data={data} period={period} onPeriod={setPeriod} />}
    </>
  )
}

import { useCallback, useState } from 'react'
import { Field, LoadError, Loading, PageHead } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getAdviseeWorkload, getAdvisees } from '../../services/advising.js'
import WorkloadView from '../WorkloadView.jsx'

function Workload({ id }) {
  const [period, setPeriod] = useState('')
  const { data, error, loading, reload } = useAsync(useCallback(() => getAdviseeWorkload(id, period), [id, period]))
  if (loading && !data) return <Loading label="Loading workload" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return <WorkloadView data={data} period={period} onPeriod={setPeriod} />
}

export default function AdvisorWorkloadPage() {
  const { data, error, loading, reload } = useAsync(getAdvisees)
  const [id, setId] = useState('')
  if (loading) return <Loading label="Loading advisees" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const chosen = id || data[0]?.student_id
  return (
    <>
      <PageHead title="Workload" note="Credit load and conflicts of your advisees." />
      {data.length === 0 ? <p className="muted">No students are assigned to you yet.</p> : (
        <>
          <div className="course-pick">
            <Field as="select" label="Advisee" name="advisee" value={chosen} onChange={(e) => setId(e.target.value)}>
              {data.map((s) => <option key={s.student_id} value={s.student_id}>{s.student_number}, {s.full_name}</option>)}
            </Field>
          </div>
          <Workload key={chosen} id={chosen} />
        </>
      )}
    </>
  )
}

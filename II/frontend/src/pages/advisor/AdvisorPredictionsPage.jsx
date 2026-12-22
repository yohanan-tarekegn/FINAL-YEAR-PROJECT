import { useCallback, useState } from 'react'
import { Field, LoadError, Loading, PageHead } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getAdviseePredictions, getAdvisees } from '../../services/advising.js'
import PredictionsView from '../PredictionsView.jsx'

function Predictions({ id }) {
  const { data, error, loading, reload } = useAsync(useCallback(() => getAdviseePredictions(id), [id]))
  if (loading) return <Loading label="Loading predictions" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return <PredictionsView data={data} />
}

export default function AdvisorPredictionsPage() {
  const { data, error, loading, reload } = useAsync(getAdvisees)
  const [id, setId] = useState('')
  if (loading) return <Loading label="Loading advisees" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const chosen = id || data[0]?.student_id
  return (
    <>
      <PageHead title="Predictions" note="Stored estimates for your advisees. They support your judgement and are not decisions." />
      {data.length === 0 ? <p className="muted">No students are assigned to you yet.</p> : (
        <>
          <div className="course-pick">
            <Field as="select" label="Advisee" name="advisee" value={chosen} onChange={(e) => setId(e.target.value)}>
              {data.map((s) => <option key={s.student_id} value={s.student_id}>{s.student_number}, {s.full_name}</option>)}
            </Field>
          </div>
          <Predictions key={chosen} id={chosen} />
        </>
      )}
    </>
  )
}

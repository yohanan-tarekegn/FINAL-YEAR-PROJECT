import { LoadError, Loading, PageHead } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getPredictions } from '../../services/advising.js'
import PredictionsView from '../PredictionsView.jsx'

export default function PredictionsPage() {
  const { data, error, loading, reload } = useAsync(getPredictions)
  return (
    <>
      <PageHead title="Predictions" note="Course-level and semester-level estimates, kept separate from your official results." />
      {loading ? <Loading label="Loading predictions" /> : error ? <LoadError error={error} onRetry={reload} /> : <PredictionsView data={data} />}
    </>
  )
}

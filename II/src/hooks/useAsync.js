import { useCallback, useEffect, useState } from 'react'

// Loads data and reports loading, error, and reload in one place.
export function useAsync(load) {
  const [state, setState] = useState({ data: null, error: null, loading: true })
  const reload = useCallback(
    () => load().then(
      (data) => setState({ data, error: null, loading: false }),
      (error) => setState((s) => ({ ...s, error, loading: false })),
    ),
    [load],
  )
  useEffect(() => { reload() }, [reload])
  return { ...state, reload }
}

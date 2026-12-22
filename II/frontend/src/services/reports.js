import { API_BASE, USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)

const qs = (params) => {
  const q = new URLSearchParams(Object.entries(params).filter(([, v]) => v))
  return q.toString() ? `?${q}` : ''
}

export const getDepartmentDashboard = live(() => request('/department/dashboard/'))
export const getDepartmentProgrammes = live(() => request('/department/programmes/'))
export const getReportFilters = live(() => request('/department/filters/'))
export const getDepartmentReport = live((kind, params) => request(`/department/reports/${kind}/${qs(params)}`))
export const getPlacementReport = live((kind, params) => request(`/placement/reports/${kind}/${qs(params)}`))

// The CSV comes from the server for the same filters; the session cookie is sent with the request.
export const downloadReport = live(async (path, params, name) => {
  const res = await fetch(`${API_BASE}${path}${qs({ ...params, export: 'csv' })}`, { credentials: 'include' })
  if (!res.ok) throw new ApiError('The report could not be exported. Try again.', res.status)
  const url = URL.createObjectURL(await res.blob())
  const a = Object.assign(document.createElement('a'), { href: url, download: `${name}.csv` })
  document.body.append(a)
  a.click()
  a.remove()
  URL.revokeObjectURL(url)
})

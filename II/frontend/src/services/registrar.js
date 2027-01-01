import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

// Registrar pages work on real schedule data, so they need the Django backend.
const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)

export const getEntryPoints = live((option, page = 1) => request(`/registrar/entry-points/?page=${page}${option ? `&option=${option}` : ''}`))
export const addEntryPoint = live((body) => request('/registrar/entry-points/', { method: 'POST', body }))
export const deleteEntryPoint = live((id) => request(`/registrar/entry-points/${id}/`, { method: 'DELETE' }))
export const uploadEntryPoints = live((file, mode) => {
  const body = new FormData()
  body.append('file', file); body.append('mode', mode)
  return request('/registrar/entry-points/upload/', { method: 'POST', body })
})
export const getPeriods = live(() => request('/registrar/periods/'))
export const createPeriod = live((body) => request('/registrar/periods/', { method: 'POST', body }))
export const editPeriod = live((id, body) => request(`/registrar/periods/${id}/`, { method: 'PATCH', body }))
export const closePeriod = live((id) => request(`/registrar/periods/${id}/close/`, { method: 'POST', body: {} }))
export const getReadiness = live((id) => request(`/registrar/periods/${id}/publish/`))
export const publishPeriod = live((id) => request(`/registrar/periods/${id}/publish/`, { method: 'POST', body: {} }))
export const getEvents = live((id, kind, page = 1) => request(`/registrar/periods/${id}/events/?kind=${kind}&page=${page}`))
export const addEvent = live((id, body) => request(`/registrar/periods/${id}/events/`, { method: 'POST', body }))
export const deleteEvent = live((id) => request(`/registrar/events/${id}/`, { method: 'DELETE' }))
export const uploadEvents = live((id, file, kind, mode) => {
  const body = new FormData()
  body.append('file', file); body.append('kind', kind); body.append('mode', mode)
  return request(`/registrar/periods/${id}/upload/`, { method: 'POST', body })
})

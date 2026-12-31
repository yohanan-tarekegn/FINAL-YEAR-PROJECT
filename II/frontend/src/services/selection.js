import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

// Selection advice works on the student's own requests, so it needs the Django backend.
const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)

export const getSelection = live(() => request('/students/me/selection/'))
export const startRequest = live(() => request('/students/me/selection/requests/', { method: 'POST', body: {} }))
export const saveRequest = live((id, body) => request(`/students/me/selection/requests/${id}/`, { method: 'PUT', body }))
export const submitRequest = live((id) => request(`/students/me/selection/requests/${id}/submit/`, { method: 'POST', body: {} }))
export const cancelRequest = live((id) => request(`/students/me/selection/requests/${id}/`, { method: 'DELETE' }))
export const getRequests = live(() => request('/students/me/selection/requests/'))

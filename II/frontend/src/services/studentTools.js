import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

// These pages work on real records, so they need the Django backend (no preview data).
const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)

export const getWorkload = live((period) => request(`/students/me/workload/${period ? `?period=${period}` : ''}`))
export const saveWorkload = live((period) => request('/students/me/workload/', { method: 'POST', body: { period } }))
export const getNotifications = live((page = 1) => request(`/notifications/?page=${page}`))
export const markRead = live((id) => request(`/notifications/${id}/read/`, { method: 'POST' }))
export const markAllRead = live(() => request('/notifications/read-all/', { method: 'POST' }))

export const getStudyPlan = live(() => request('/students/me/study-plan/'))
export const addStudyItem = live((body) => request('/students/me/study-plan/items/', { method: 'POST', body }))
export const editStudyItem = live((id, body) => request(`/study-plan-items/${id}/`, { method: 'PATCH', body }))
export const saveAvailability = live((slots, resting_hours) => request('/students/me/study-plan/availability/', { method: 'PUT', body: { slots, ...(resting_hours !== undefined ? { resting_hours } : {}) } }))

export const getPredictions = live(() => request('/students/me/predictions/'))

export const getAdvice = live((page = 1) => request(`/students/me/advice/?page=${page}`))
export const requestAdvice = live((body) => request('/students/me/advice/', { method: 'POST', body }))
export const requestPrediction = live((body) => request('/students/me/predictions/', { method: 'POST', body }))
export const getHistory = live((type, period, page = 1) => request(`/students/me/history/?type=${type}&page=${page}${period ? `&period=${period}` : ''}`))

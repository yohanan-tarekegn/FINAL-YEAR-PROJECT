import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

// Advising works on real records, so it needs the Django backend (no preview data).
const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)

export const getStudentAdvising = live(() => request('/students/me/advising/'))
export const askGuidance = live((topic) => request('/students/me/advising/guidance/', { method: 'POST', body: { topic } }))

export const getAdvisorDashboard = live(() => request('/advisor/dashboard/'))
export const getAdvisees = live(() => request('/advisor/advisees/'))
export const getAdviseeProgress = live((id) => request(`/advisor/advisees/${id}/progress/`))
export const getAdvisorSessions = live(() => request('/advisor/sessions/'))
export const addSession = live((body) => request('/advisor/sessions/', { method: 'POST', body }))
export const updateSession = live((id, body) => request(`/advisor/sessions/${id}/`, { method: 'PATCH', body }))
export const getAdvisorRecommendations = live(() => request('/advisor/recommendations/'))
export const addRecommendation = live((body) => request('/advisor/recommendations/', { method: 'POST', body }))
export const getAssignmentChoices = live(() => request('/admin/structure/advisor-assignments/choices/'))

export const getWorkload = live((period) => request(`/students/me/workload/${period ? `?period=${period}` : ''}`))
export const getAdviseeWorkload = live((id, period) => request(`/advisor/advisees/${id}/workload/${period ? `?period=${period}` : ''}`))
export const getNotifications = live(() => request('/notifications/'))
export const markRead = live((id) => request(`/notifications/${id}/read/`, { method: 'POST' }))
export const markAllRead = live(() => request('/notifications/read-all/', { method: 'POST' }))

export const getStudyPlan = live(() => request('/students/me/study-plan/'))
export const addStudyItem = live((body) => request('/students/me/study-plan/items/', { method: 'POST', body }))
export const editStudyItem = live((id, body) => request(`/study-plan-items/${id}/`, { method: 'PATCH', body }))
export const saveAvailability = live((slots) => request('/students/me/study-plan/availability/', { method: 'PUT', body: { slots } }))

export const getPredictions = live(() => request('/students/me/predictions/'))
export const getAdviseePredictions = live((id) => request(`/advisor/advisees/${id}/predictions/`))

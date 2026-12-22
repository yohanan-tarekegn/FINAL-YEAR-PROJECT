import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

// The lecturer workspace works on real records, so it needs the Django backend (no preview data).
const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)

export const getLecturerDashboard = live(() => request('/lecturer/dashboard/'))
export const getLecturerCourses = live(() => request('/lecturer/courses/'))
export const getLecturerCourse = live((id) => request(`/lecturer/courses/${id}/`))
export const addAssessment = live((offeringId, body) => request(`/lecturer/courses/${offeringId}/assessments/`, { method: 'POST', body }))
export const updateAssessment = live((id, body) => request(`/lecturer/assessments/${id}/`, { method: 'PATCH', body }))
export const deleteAssessment = live((id) => request(`/lecturer/assessments/${id}/`, { method: 'DELETE' }))
export const getScores = live((id) => request(`/lecturer/assessments/${id}/scores/`))
export const saveScores = live((id, scores) => request(`/lecturer/assessments/${id}/scores/`, { method: 'PUT', body: { scores } }))
export const getLecturerResults = live(() => request('/lecturer/results/'))

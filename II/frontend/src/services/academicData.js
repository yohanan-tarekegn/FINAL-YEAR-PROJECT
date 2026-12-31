import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

// These pages work on the student's own records, so they need the Django backend.
const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)
const me = (path, method, body) => request(`/students/me${path}`, { method, body })

export const getAcademicData = live(() => request('/students/me/academic-data/'))
export const chooseProgramme = live((programme_id) => me('/programme/', 'PUT', { programme_id }))

export const addCourse = live((body) => me('/courses/', 'POST', body))
export const editCourse = live((id, body) => me(`/courses/${id}/`, 'PATCH', body))
export const deleteCourse = live((id) => request(`/students/me/courses/${id}/`, { method: 'DELETE' }))
export const addMark = live((courseId, body) => me(`/courses/${courseId}/marks/`, 'POST', body))
export const editMark = live((id, body) => me(`/marks/${id}/`, 'PATCH', body))
export const deleteMark = live((id) => request(`/students/me/marks/${id}/`, { method: 'DELETE' }))

export const addResult = live((body) => me('/semester-results/', 'POST', body))
export const editResult = live((id, body) => me(`/semester-results/${id}/`, 'PATCH', body))
export const deleteResult = live((id) => request(`/students/me/semester-results/${id}/`, { method: 'DELETE' }))

export const addFactor = live((body) => me('/external-factors/', 'POST', body))
export const editFactor = live((id, body) => me(`/external-factors/${id}/`, 'PATCH', body))
export const deleteFactor = live((id) => request(`/students/me/external-factors/${id}/`, { method: 'DELETE' }))

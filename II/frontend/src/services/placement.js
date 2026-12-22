import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)

// Placement personnel
export const listPlacement = live((resource, query = '') => request(`/placement/${resource}/${query}`))
export const savePlacement = live((resource, id, body) =>
  id ? request(`/placement/${resource}/${id}/`, { method: 'PATCH', body }) : request(`/placement/${resource}/`, { method: 'POST', body }))
export const deletePlacement = live((resource, id) => request(`/placement/${resource}/${id}/`, { method: 'DELETE' }))
export const getPlacementEvaluation = live((id) => request(`/placement/evaluations/${id}/`))
export const getStudentChoices = live(() => request('/placement/student-choices/'))

// Student
export const getSelection = live(() => request('/students/me/selection/'))
export const savePreferences = live((stage, preferences) =>
  request('/students/me/selection/preferences/', { method: 'PUT', body: { stage, preferences } }))
export const runEvaluation = live((stage) => request('/students/me/selection/evaluate/', { method: 'POST', body: { stage } }))

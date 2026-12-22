import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

// These pages work on real records, so they need the Django backend (no preview data).
const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)

export const listStructure = live((resource, query = '') => request(`/admin/structure/${resource}/${query}`))
export const saveStructure = live((resource, id, body) =>
  id ? request(`/admin/structure/${resource}/${id}/`, { method: 'PATCH', body }) : request(`/admin/structure/${resource}/`, { method: 'POST', body }))
export const deleteStructure = live((resource, id) => request(`/admin/structure/${resource}/${id}/`, { method: 'DELETE' }))
export const getInstructors = live(() => request('/admin/structure/instructors/'))

export const getRoles = live(() => request('/admin/roles/'))
export const getConfiguration = live(() => request('/admin/configuration/'))
export const saveSetting = live((key, value) => request(`/admin/configuration/${key}/`, { method: 'PATCH', body: { value } }))
export const getAudit = live((query = '') => request(`/admin/audit/${query}`))

export const getImportFormats = live(() => request('/admin/imports/'))
export const runImport = live((kind, fileName, content, commit) =>
  request('/admin/imports/', { method: 'POST', body: { kind, file_name: fileName, content, commit } }))

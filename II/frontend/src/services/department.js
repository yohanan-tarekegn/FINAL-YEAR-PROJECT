import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

// Department head pages work on real curriculum data, so they need the Django backend.
const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)
const send = (path, method, body = {}) => request(`/department${path}`, { method, body })

export const getProgrammes = live(() => request('/department/programmes/'))
export const addProgramme = live((name) => send('/programmes/', 'POST', { name }))
export const getCurricula = live(() => request('/department/curricula/'))
export const createCurriculum = live((body) => send('/curricula/', 'POST', body))
export const getCurriculum = live((id) => request(`/department/curricula/${id}/`))
export const deleteCurriculum = live((id) => request(`/department/curricula/${id}/`, { method: 'DELETE' }))
export const addCurriculumCourse = live((id, body) => send(`/curricula/${id}/courses/`, 'POST', body))
export const editCurriculumCourse = live((id, course, body) => send(`/curricula/${id}/courses/${course}/`, 'PATCH', body))
export const removeCurriculumCourse = live((id, course) => request(`/department/curricula/${id}/courses/${course}/`, { method: 'DELETE' }))
export const getCurriculumReadiness = live((id) => request(`/department/curricula/${id}/publish/`))
export const publishCurriculum = live((id) => send(`/curricula/${id}/publish/`, 'POST'))
export const retireCurriculum = live((id) => send(`/curricula/${id}/retire/`, 'POST'))
export const uploadCurriculum = live((id, file, mode) => {
  const body = new FormData()
  body.append('file', file); body.append('mode', mode)
  return request(`/department/curricula/${id}/upload/`, { method: 'POST', body })
})

export const getCourses = live((q = '', page = 1) => request(`/department/courses/?page=${page}${q ? `&q=${encodeURIComponent(q)}` : ''}`))
export const addCourse = live((body) => send('/courses/', 'POST', body))
export const editCourse = live((id, body) => send(`/courses/${id}/`, 'PATCH', body))
export const setPrerequisites = live((id, prerequisites) => send(`/courses/${id}/prerequisites/`, 'PUT', { prerequisites }))

export const getOfferings = live((period, page = 1) => request(`/department/offerings/?page=${page}${period ? `&period=${period}` : ''}`))
export const addOffering = live((body) => send('/offerings/', 'POST', body))
export const deleteOffering = live((id) => request(`/department/offerings/${id}/`, { method: 'DELETE' }))
export const assignLecturer = live((id, staff_id) => send(`/offerings/${id}/assignments/`, 'POST', { staff_id }))
export const unassignLecturer = live((id, staff) => request(`/department/offerings/${id}/assignments/${staff}/`, { method: 'DELETE' }))

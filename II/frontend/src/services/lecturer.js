import { USE_MOCK } from '../config/env.js'
import { ApiError, request } from './http.js'

// Lecturer pages work on real assignments, so they need the Django backend.
const live = (fn) => (...args) =>
  USE_MOCK ? Promise.reject(new ApiError('This page needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)) : fn(...args)
const qs = (params) => {
  const q = new URLSearchParams(Object.entries(params).filter(([, v]) => v))
  return q.toString() ? `?${q}` : ''
}

export const getCourses = live(() => request('/lecturer/courses/'))
export const getStudents = live((course) => request(`/lecturer/students/${qs({ course })}`))
export const getHistory = live((filters) => request(`/lecturer/history/${qs(filters)}`))

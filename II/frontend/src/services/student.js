import { USE_MOCK } from '../config/env.js'
import { studentDashboard } from '../mocks/studentDashboard.js'
import { studentProgress } from '../mocks/studentRecords.js'
import { request } from './http.js'

export const getStudentDashboard = () =>
  USE_MOCK ? Promise.resolve(structuredClone(studentDashboard)) : request('/students/me/dashboard/')

export const setStudyTaskStatus = (id, completion_status) =>
  USE_MOCK
    ? Promise.resolve({ study_plan_item_id: id, completion_status })
    : request(`/study-plan-items/${id}/`, { method: 'PATCH', body: { completion_status } })

export const getStudentProgress = () =>
  USE_MOCK ? Promise.resolve(structuredClone(studentProgress)) : request('/students/me/progress/')

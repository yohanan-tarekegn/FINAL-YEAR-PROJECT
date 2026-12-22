import { USE_MOCK } from '../config/env.js'
import { studentDashboard } from '../mocks/studentDashboard.js'
import { studentCourses, studentProfile, studentProgress, studentRecords } from '../mocks/studentRecords.js'
import { request } from './http.js'

export const getStudentDashboard = () =>
  USE_MOCK ? Promise.resolve(structuredClone(studentDashboard)) : request('/students/me/dashboard/')

export const setStudyTaskStatus = (id, completion_status) =>
  USE_MOCK
    ? Promise.resolve({ study_plan_item_id: id, completion_status })
    : request(`/study-plan-items/${id}/`, { method: 'PATCH', body: { completion_status } })

const read = (mock, path) => (USE_MOCK ? Promise.resolve(structuredClone(mock)) : request(path))
export const getStudentProfile = () => read(studentProfile, '/students/me/profile/')
export const getStudentRecords = () => read(studentRecords, '/students/me/records/')
export const getStudentCourses = () => read(studentCourses, '/students/me/courses/')
export const getStudentProgress = () => read(studentProgress, '/students/me/progress/')

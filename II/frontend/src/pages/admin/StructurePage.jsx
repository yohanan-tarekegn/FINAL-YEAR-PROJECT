import { useState } from 'react'
import { LoadError, Loading, PageHead, Tag } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getAssignmentChoices } from '../../services/advising.js'
import { deleteStructure, getInstructors, listStructure, saveStructure } from '../../services/adminSystem.js'
import './admin.css'

import ResourceManager, { opt } from './ResourceManager.jsx'

const api = { list: listStructure, save: saveStructure, remove: deleteStructure }
const STATUS_TONE = { active: 'good', inactive: 'neutral', open: 'good', planned: 'neutral', closed: 'neutral' }

// One entry per kind of record. `fields` drives the form; `columns` drives the table.
const RESOURCES = [
  { key: 'departments', label: 'Departments', idKey: 'department_id', noun: 'department',
    columns: [['department_code', 'Code'], ['department_name', 'Name']],
    fields: [{ name: 'department_code', label: 'Code', required: true }, { name: 'department_name', label: 'Name', required: true }] },
  { key: 'programmes', label: 'Programmes', idKey: 'programme_id', noun: 'programme',
    columns: [['department_code', 'Department'], ['programme_code', 'Code'], ['programme_name', 'Name']],
    fields: [{ name: 'department', label: 'Department', type: 'select', required: true, options: (l) => opt(l.departments, 'department_id', (d) => `${d.department_code}, ${d.department_name}`) },
      { name: 'programme_code', label: 'Code', required: true }, { name: 'programme_name', label: 'Name', required: true }] },
  { key: 'courses', label: 'Courses', idKey: 'course_id', noun: 'course',
    columns: [['course_code', 'Code'], ['course_title', 'Title'], ['credit_hours', 'Credits'], ['status', 'Status', (v) => <Tag tone={STATUS_TONE[v]}>{v}</Tag>]],
    fields: [{ name: 'course_code', label: 'Code', required: true }, { name: 'course_title', label: 'Title', required: true },
      { name: 'credit_hours', label: 'Credit hours', type: 'number', step: '0.5', min: '0.5', required: true },
      { name: 'description', label: 'Description', as: 'textarea' },
      { name: 'status', label: 'Status', type: 'select', required: true, fixed: [['active', 'Active'], ['inactive', 'Inactive']], initial: 'active' }] },
  { key: 'periods', label: 'Academic periods', idKey: 'academic_period_id', noun: 'period',
    columns: [['academic_year', 'Year'], ['semester', 'Semester'], ['start_date', 'Starts'], ['end_date', 'Ends'], ['status', 'Status', (v) => <Tag tone={STATUS_TONE[v]}>{v}</Tag>]],
    fields: [{ name: 'academic_year', label: 'Academic year (for example 2026/27)', required: true }, { name: 'semester', label: 'Semester', required: true },
      { name: 'start_date', label: 'Start date', type: 'date', required: true }, { name: 'end_date', label: 'End date', type: 'date', required: true },
      { name: 'status', label: 'Status', type: 'select', required: true, fixed: [['planned', 'Planned'], ['open', 'Open'], ['closed', 'Closed']], initial: 'planned' }] },
  { key: 'curricula', label: 'Curriculum versions', idKey: 'curriculum_version_id', noun: 'curriculum version',
    columns: [['programme_code', 'Programme'], ['version_name', 'Version'], ['effective_from', 'From'], ['effective_to', 'To'], ['course_count', 'Courses'], ['student_count', 'Students']],
    fields: [{ name: 'programme', label: 'Programme', type: 'select', required: true, options: (l) => opt(l.programmes, 'programme_id', (p) => `${p.programme_code}, ${p.programme_name}`) },
      { name: 'version_name', label: 'Version name', required: true }, { name: 'effective_from', label: 'Effective from', type: 'date', required: true },
      { name: 'effective_to', label: 'Effective to (optional)', type: 'date' }] },
  { key: 'curriculum-courses', label: 'Curriculum courses', idKey: 'curriculum_course_id', noun: 'curriculum course', filter: { param: 'curriculum_version', lookup: 'curricula', id: 'curriculum_version_id', label: (v) => `${v.programme_code}, ${v.version_name}` },
    columns: [['course_code', 'Code'], ['course_title', 'Title'], ['credit_hours', 'Credits'], ['requirement_type', 'Type'], ['recommended_year', 'Year'], ['recommended_semester', 'Semester']],
    fields: [{ name: 'curriculum_version', label: 'Curriculum version', type: 'select', required: true, options: (l) => opt(l.curricula, 'curriculum_version_id', (v) => `${v.programme_code}, ${v.version_name}`) },
      { name: 'course', label: 'Course', type: 'select', required: true, options: (l) => opt(l.courses.filter((c) => c.status === 'active'), 'course_id', (c) => `${c.course_code}, ${c.course_title}`) },
      { name: 'requirement_type', label: 'Type', type: 'select', required: true, fixed: [['core', 'Core'], ['elective', 'Elective']], initial: 'core' },
      { name: 'recommended_year', label: 'Recommended year', type: 'number', min: '1' }, { name: 'recommended_semester', label: 'Recommended semester', type: 'number', min: '1' }] },
  { key: 'prerequisites', label: 'Prerequisites', idKey: 'prerequisite_id', noun: 'prerequisite',
    columns: [['course_code', 'Course'], ['prerequisite_course_code', 'Requires'], ['prerequisite_type', 'Type'], ['is_verified', 'Verified', (v) => <Tag tone={v ? 'good' : 'warning'}>{v ? 'Verified' : 'Unverified'}</Tag>]],
    fields: [{ name: 'course', label: 'Course', type: 'select', required: true, options: (l) => opt(l.courses, 'course_id', (c) => `${c.course_code}, ${c.course_title}`) },
      { name: 'prerequisite_course', label: 'Requires', type: 'select', required: true, options: (l) => opt(l.courses, 'course_id', (c) => `${c.course_code}, ${c.course_title}`) },
      { name: 'prerequisite_type', label: 'Type', required: true, initial: 'required' },
      { name: 'is_verified', label: 'Confirmed from approved curriculum documents', type: 'checkbox', initial: false }] },
  { key: 'offerings', label: 'Offerings', idKey: 'offering_id', noun: 'offering', filter: { param: 'academic_period', lookup: 'periods', id: 'academic_period_id', label: (p) => `${p.academic_year} ${p.semester}` },
    columns: [['period_label', 'Period'], ['course_code', 'Code'], ['course_title', 'Course'], ['section', 'Section'], ['instructor_name', 'Instructor']],
    fields: [{ name: 'course', label: 'Course', type: 'select', required: true, options: (l) => opt(l.courses.filter((c) => c.status === 'active'), 'course_id', (c) => `${c.course_code}, ${c.course_title}`) },
      { name: 'academic_period', label: 'Academic period', type: 'select', required: true, options: (l) => opt(l.periods.filter((p) => p.status !== 'closed'), 'academic_period_id', (p) => `${p.academic_year} ${p.semester}`) },
      { name: 'section', label: 'Section', required: true, initial: 'A' },
      { name: 'instructor_staff', label: 'Instructor (optional)', type: 'select', options: (l) => opt(l.instructors, 'staff_id', (i) => `${i.full_name} (${i.staff_number})`) }] },
  { key: 'timetable-events', label: 'Timetable', idKey: 'timetable_event_id', noun: 'timetable event', filter: { param: 'offering', lookup: 'offerings', id: 'offering_id', label: (o) => `${o.course_code} ${o.section}, ${o.period_label}` },
    columns: [['course_code', 'Course'], ['section', 'Section'], ['event_type', 'Type'], ['start_datetime', 'Starts', (v) => new Date(v).toLocaleString()], ['end_datetime', 'Ends', (v) => new Date(v).toLocaleString()], ['location', 'Location']],
    fields: [{ name: 'offering', label: 'Course offering', type: 'select', required: true, options: (l) => opt(l.offerings, 'offering_id', (o) => `${o.course_code} ${o.section}, ${o.period_label}`) },
      { name: 'event_type', label: 'Type', type: 'select', required: true, fixed: [['lecture', 'Lecture'], ['lab', 'Lab'], ['tutorial', 'Tutorial'], ['examination', 'Examination']], initial: 'lecture' },
      { name: 'start_datetime', label: 'Starts', type: 'datetime-local', required: true }, { name: 'end_datetime', label: 'Ends', type: 'datetime-local', required: true },
      { name: 'location', label: 'Location (optional)' }] },
  { key: 'advisor-assignments', label: 'Advisor assignments', idKey: 'advisor_assignment_id', noun: 'advisor assignment', base: 'advisor-assignments',
    columns: [['student_number', 'Student'], ['student_name', 'Name'], ['advisor_name', 'Advisor'], ['assigned_from', 'From'], ['assigned_to', 'To']],
    fields: [{ name: 'student', label: 'Student', type: 'select', required: true, options: (l) => opt(l.choices.students, 'student_id', (s) => s.label) },
      { name: 'advisor_staff', label: 'Advisor (same department)', type: 'select', required: true, options: (l) => opt(l.choices.advisors, 'staff_id', (a) => a.label) },
      { name: 'assigned_from', label: 'From', type: 'date', required: true }, { name: 'assigned_to', label: 'To (set a date to end the assignment)', type: 'date' }] },
]

async function loadLookups() {
  const [departments, programmes, courses, periods, curricula, instructors, choices, offerings] = await Promise.all([
    listStructure('departments'), listStructure('programmes'), listStructure('courses'),
    listStructure('periods'), listStructure('curricula'), getInstructors(), getAssignmentChoices(), listStructure('offerings')])
  return { departments, programmes, courses, periods, curricula, instructors, choices, offerings }
}

export default function StructurePage() {
  const { data: lookups, error, loading, reload } = useAsync(loadLookups)
  const [tab, setTab] = useState(RESOURCES[0].key)
  if (loading) return <Loading label="Loading academic structure" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const resource = RESOURCES.find((r) => r.key === tab)
  return (
    <>
      <PageHead title="Academic Structure" note="Departments, programmes, courses, curricula, prerequisites, and offerings. Records that have history are deactivated or closed, never deleted." />
      <div className="tabs" role="tablist">
        {RESOURCES.map((r) => <button key={r.key} type="button" role="tab" aria-selected={r.key === tab} onClick={() => setTab(r.key)}>{r.label}</button>)}
      </div>
      <ResourceManager key={tab} api={api} resource={resource} lookups={lookups} refreshLookups={reload} />
    </>
  )
}


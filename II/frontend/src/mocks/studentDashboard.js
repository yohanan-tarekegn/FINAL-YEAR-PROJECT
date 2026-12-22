// Fictional sample data. Shapes follow the data dictionary in Chapter Four.
export const studentDashboard = {
  student: {
    student_number: 'HU/0000/16', programme_name: 'BSc in Computer Science', department_name: 'Computer Science',
    academic_status: 'Good standing', year: 'Year 4',
  },
  period: { academic_year: '2026/27', semester: 'Semester I' },
  features: { prediction: true, study_plan: true },
  semester_summaries: [
    { label: '2023/24 Semester I', semester_gpa: 3.12 }, { label: '2023/24 Semester II', semester_gpa: 3.28 },
    { label: '2024/25 Semester I', semester_gpa: 3.05 }, { label: '2024/25 Semester II', semester_gpa: 3.41 },
    { label: '2025/26 Semester I', semester_gpa: 3.36 }, { label: '2025/26 Semester II', semester_gpa: 3.52 },
  ],
  cumulative_gpa: 3.29,
  estimate: {
    label: '2026/27 Semester I', predicted_value: 3.4, prediction_time: '2026-12-14', version_label: 'sample-0.1',
    explanation_summary: 'Based on earlier semester results and first-test scores.',
  },
  progress: { completed_credits: 107, registered_credits: 17, required_credits: 142 },
  registrations: [
    { registration_id: 'r1', course_code: 'CoSc4011', course_title: 'Compiler Design', credit_hours: 4, assessed: 35, score: 19, is_early_warning: true },
    { registration_id: 'r2', course_code: 'CoSc4021', course_title: 'Computer Graphics', credit_hours: 3, assessed: 30, score: 25, is_early_warning: false },
    { registration_id: 'r3', course_code: 'CoSc4031', course_title: 'Network Administration', credit_hours: 3, assessed: 20, score: 17, is_early_warning: false },
    { registration_id: 'r4', course_code: 'CoSc4041', course_title: 'Machine Learning', credit_hours: 4, assessed: 30, score: 23, is_early_warning: false },
    { registration_id: 'r5', course_code: 'CoSc4051', course_title: 'Final Project I', credit_hours: 3, assessed: 0, score: null, is_early_warning: false },
  ],
  alerts: [
    { id: 'a1', kind: 'warning', title: 'Compiler Design needs a review', reason: 'You have 19 of the first 35 marks, below your results in earlier programming courses.', action: 'See the estimate', to: '/student/predictions' },
    { id: 'a2', kind: 'conflict', title: 'Two deadlines on 28 December', reason: 'Machine Learning assignment and Computer Graphics presentation are due the same day.', action: 'Open workload', to: '/student/workload' },
    { id: 'a3', kind: 'info', title: 'Advising session on 30 December', reason: 'Your advisor asked to discuss elective choices for next semester.', action: 'Open advising', to: '/student/advising' },
  ],
  deadlines: [
    { id: 'd1', date: '2026-12-24', title: 'Lab report 4', course: 'Network Administration', clash: false },
    { id: 'd2', date: '2026-12-28', title: 'Assignment 2', course: 'Machine Learning', clash: true },
    { id: 'd3', date: '2026-12-28', title: 'Group presentation', course: 'Computer Graphics', clash: true },
    { id: 'd4', date: '2027-01-04', title: 'Second test', course: 'Compiler Design', clash: false },
  ],
  study_plan: [
    { study_plan_item_id: 's1', title: 'Review parsing tables', course: 'Compiler Design', estimated_minutes: 90, completion_status: 'completed' },
    { study_plan_item_id: 's2', title: 'Practise shift-reduce exercises', course: 'Compiler Design', estimated_minutes: 60, completion_status: 'not_started' },
    { study_plan_item_id: 's3', title: 'Prepare the shading slides', course: 'Computer Graphics', estimated_minutes: 120, completion_status: 'in_progress' },
    { study_plan_item_id: 's4', title: 'Clean the assignment dataset', course: 'Machine Learning', estimated_minutes: 75, completion_status: 'not_started' },
  ],
}

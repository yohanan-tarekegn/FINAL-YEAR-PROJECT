// Fictional sample data. Shapes follow the API: /students/me/profile, records, courses, progress.
export const studentProfile = {
  full_name: 'Selam Bekele', username: 'selam.b', email: 'selam.b@example.edu', student_number: 'HU/0000/16',
  admission_year: 2023, academic_status: 'Good standing', programme_name: 'BSc in Computer Science',
  programme_code: 'SAMPLE-CS', department_name: 'Computer Science', curriculum_version: 'Sample curriculum',
}

const final = (letter_grade, grade_points) => ({ letter_grade, grade_points, total_score: null, result_status: 'final', finalized_at: '2026-06-30T10:00:00+03:00' })
const course = (n, code, course_title, credit_hours, attempt_number, final_result, assessments = []) =>
  ({ registration_id: `r${n}`, course_code: code, course_title, credit_hours, attempt_number, registration_status: final_result ? 'completed' : 'registered', assessments, final_result })

export const studentRecords = {
  periods: [
    {
      label: '2026/27 Semester I', status: 'open', summary: null,
      courses: [
        course(1, 'SAMPLE-401', 'Compiler Design', 4, 1, null, [{ title: 'First test', weight: 15, score: 8 }, { title: 'Assignment 1', weight: 20, score: 11 }, { title: 'Second test', weight: 25, score: null }]),
        course(2, 'SAMPLE-404', 'Machine Learning', 4, 1, null, [{ title: 'Test 1', weight: 30, score: 23 }, { title: 'Assignment 2', weight: 15, score: null }]),
      ],
    },
    {
      label: '2025/26 Semester II', status: 'closed',
      summary: { semester_credits: 17, semester_gpa: 3.52, cumulative_gpa: 3.29, source: 'official' },
      courses: [course(3, 'SAMPLE-H61', 'Sample course 6.1', 6, 1, final('B', 3)), course(4, 'SAMPLE-H62', 'Sample course 6.2', 6, 1, final('A', 4)), course(5, 'SAMPLE-H63', 'Sample course 6.3', 5, 1, final('B', 3))],
    },
    {
      label: '2025/26 Semester I', status: 'closed',
      summary: { semester_credits: 17, semester_gpa: 3.36, cumulative_gpa: 3.25, source: 'official' },
      courses: [course(6, 'SAMPLE-HR', 'Sample course (repeated)', 6, 2, final('B', 3)), course(7, 'SAMPLE-H52', 'Sample course 5.2', 6, 1, final('B', 3))],
    },
    {
      label: '2024/25 Semester I', status: 'closed',
      summary: { semester_credits: 18, semester_gpa: 3.05, cumulative_gpa: 3.15, source: 'official' },
      courses: [course(8, 'SAMPLE-HR', 'Sample course (repeated)', 6, 1, final('F', 0)), course(9, 'SAMPLE-H31', 'Sample course 3.1', 6, 1, final('C', 2))],
    },
  ],
}

export const studentCourses = {
  curriculum: { version_name: 'Sample curriculum' },
  courses: [
    { course_code: 'SAMPLE-H11', course_title: 'Sample course 1.1', credit_hours: 6, description: null, requirement_type: 'core', recommended_year: 1, recommended_semester: 1, prerequisites: [], registered_now: false },
    { course_code: 'SAMPLE-H21', course_title: 'Sample course 2.1', credit_hours: 6, description: null, requirement_type: 'core', recommended_year: 1, recommended_semester: 2, prerequisites: [{ course_code: 'SAMPLE-H11', course_title: 'Sample course 1.1' }], registered_now: false },
    { course_code: 'SAMPLE-401', course_title: 'Compiler Design', credit_hours: 4, description: null, requirement_type: 'core', recommended_year: 4, recommended_semester: 1, prerequisites: [{ course_code: 'SAMPLE-H21', course_title: 'Sample course 2.1' }], registered_now: true },
    { course_code: 'SAMPLE-O1', course_title: 'Sample core course 1', credit_hours: 10, description: null, requirement_type: 'core', recommended_year: 4, recommended_semester: 2, prerequisites: [], registered_now: false },
  ],
}

export const studentProgress = {
  pass_rule_configured: true, curriculum: { version_name: 'Sample curriculum' }, required_credits: 142,
  totals: { completed: { courses: 18, credits: 106 }, in_progress: { courses: 5, credits: 17 }, outstanding: { courses: 2, credits: 19 } },
  courses: [
    { course_code: 'SAMPLE-H11', course_title: 'Sample course 1.1', credit_hours: 6, requirement_type: 'core', recommended_year: 1, recommended_semester: 1, status: 'completed', attempts: 1, letter_grade: 'B' },
    { course_code: 'SAMPLE-HR', course_title: 'Sample course (repeated)', credit_hours: 6, requirement_type: 'core', recommended_year: 2, recommended_semester: 1, status: 'completed', attempts: 2, letter_grade: 'B' },
    { course_code: 'SAMPLE-401', course_title: 'Compiler Design', credit_hours: 4, requirement_type: 'core', recommended_year: 4, recommended_semester: 1, status: 'in_progress', attempts: 1, letter_grade: null },
    { course_code: 'SAMPLE-O1', course_title: 'Sample core course 1', credit_hours: 10, requirement_type: 'core', recommended_year: 4, recommended_semester: 2, status: 'outstanding', attempts: 0, letter_grade: null },
  ],
}

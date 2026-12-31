// Fictional sample data (labelled "Sample data" in the app). Shape follows /students/me/progress/.
export const studentProgress = {
  source: 'student_reported', pass_rule_configured: true, curriculum: { version_label: 'Sample curriculum' }, required_credits: 142,
  totals: { completed: { courses: 18, credits: 106 }, in_progress: { courses: 5, credits: 17 }, outstanding: { courses: 2, credits: 19 } },
  gpa_trend: [
    { label: '2025/26 Semester 1', semester_gpa: 3.36, cgpa: 3.25, credits_taken: 17 },
    { label: '2025/26 Semester 2', semester_gpa: 3.52, cgpa: 3.29, credits_taken: 17 },
  ],
  extra_courses: [],
  courses: [
    { course_code: 'SAMPLE-H11', title: 'Sample course 1.1', credit_hours: 6, is_required: true, year_level: 1, semester: 1, status: 'completed', repeated: false, attempts: 1, final_grade: 'B' },
    { course_code: 'SAMPLE-HR', title: 'Sample course (repeated)', credit_hours: 6, is_required: true, year_level: 2, semester: 1, status: 'completed', repeated: true, attempts: 2, final_grade: 'B' },
    { course_code: 'SAMPLE-401', title: 'Compiler Design', credit_hours: 4, is_required: true, year_level: 4, semester: 1, status: 'in_progress', repeated: false, attempts: 1, final_grade: null },
    { course_code: 'SAMPLE-O1', title: 'Sample core course 1', credit_hours: 10, is_required: true, year_level: 4, semester: 2, status: 'outstanding', repeated: false, attempts: 0, final_grade: null },
  ],
}

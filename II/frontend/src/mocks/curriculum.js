// Fictional sample data for the preview of the department head's Curriculum page. Not real courses or students.
// course_count and prerequisite_count describe the whole curriculum version; the table below shows one semester of it.
export const curriculumPreview = {
  department: { name: 'Computer Science' },
  programme: { name: 'BSc in Computer Science' },
  version_label: '2026 curriculum',
  status: 'draft',
  course_count: 46,
  prerequisite_count: 38,
  courses: [
    { course_id: 'c1', course_code: 'CoSc4011', title: 'Compiler Design', credit_hours: 4, difficulty_label: 'hard', is_required: true, year_level: 4, semester: 1, prerequisites: ['CoSc3031'] },
    { course_id: 'c2', course_code: 'CoSc4021', title: 'Computer Graphics', credit_hours: 3, difficulty_label: 'medium', is_required: true, year_level: 4, semester: 1, prerequisites: ['CoSc3011'] },
    { course_id: 'c3', course_code: 'CoSc4031', title: 'Network Administration', credit_hours: 3, difficulty_label: 'easy', is_required: true, year_level: 4, semester: 1, prerequisites: ['CoSc3021'] },
    { course_id: 'c4', course_code: 'CoSc4041', title: 'Machine Learning', credit_hours: 4, difficulty_label: 'hard', is_required: true, year_level: 4, semester: 1, prerequisites: ['CoSc3041', 'Math3011'] },
    { course_id: 'c5', course_code: 'CoSc4051', title: 'Final Project I', credit_hours: 3, difficulty_label: 'medium', is_required: true, year_level: 4, semester: 1, prerequisites: [] },
    { course_id: 'c6', course_code: 'CoSc4061', title: 'Professional Ethics', credit_hours: 2, difficulty_label: 'easy', is_required: true, year_level: 4, semester: 1, prerequisites: [] },
  ],
}

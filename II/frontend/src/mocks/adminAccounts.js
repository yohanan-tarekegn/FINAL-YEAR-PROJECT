// Fictional people. Field names follow the User table in the data dictionary.
const CODES = { 'Computer Science': 'CS', 'Information Technology': 'IT', 'Information Systems': 'IS' }
const a = (n, full_name, username, role, department, account_status, last_login) => {
  const department_code = CODES[department] ?? null
  return {
    user_id: `acc-${n}`, full_name, username, email: `${username}@example.edu`, role, department, department_code, account_status, last_login,
    ...(role === 'student'
      ? { programme_code: `SAMPLE-${department_code}`, student_number: `SAMPLE-${1000 + n}`, admission_year: 2023 }
      : { staff_number: `SAMPLE-S-${n}` }),
  }
}

export const mockAccounts = [
  a(1, 'Selam Bekele', 'selam.b', 'student', 'Computer Science', 'active', '2026-12-22T08:14:00+03:00'),
  a(2, 'Yonas Girma', 'yonas.g', 'student', 'Information Technology', 'active', '2026-12-21T16:40:00+03:00'),
  a(3, 'Meron Tadesse', 'meron.t', 'advisor', 'Computer Science', 'active', '2026-12-22T07:55:00+03:00'),
  a(4, 'Biruk Haile', 'biruk.h', 'lecturer', 'Computer Science', 'active', '2026-12-21T10:05:00+03:00'),
  a(5, 'Liya Worku', 'liya.w', 'student', 'Information Systems', 'suspended', '2026-11-30T12:20:00+03:00'),
  a(6, 'Tamirat Desta', 'tamirat.d', 'head', 'Information Technology', 'active', '2026-12-18T09:32:00+03:00'),
  a(7, 'Hiwot Assefa', 'hiwot.a', 'placement', null, 'active', '2026-12-17T14:11:00+03:00'),
  a(8, 'Dawit Alemu', 'dawit.a', 'admin', null, 'active', '2026-12-22T08:02:00+03:00'),
  a(9, 'Rahel Mekonnen', 'rahel.m', 'student', 'Computer Science', 'active', '2026-12-20T19:47:00+03:00'),
  a(10, 'Abel Fikru', 'abel.f', 'lecturer', 'Information Systems', 'active', '2026-12-19T11:26:00+03:00'),
  a(11, 'Saron Tilahun', 'saron.t', 'student', 'Information Technology', 'deactivated', '2026-07-02T10:00:00+03:00'),
  a(12, 'Robel Lemma', 'robel.l', 'student', 'Computer Science', 'active', null),
  a(13, 'Eden Shiferaw', 'eden.s', 'advisor', 'Information Systems', 'active', '2026-12-21T13:18:00+03:00'),
  a(14, 'Kaleb Negash', 'kaleb.n', 'student', 'Computer Science', 'active', '2026-12-22T06:50:00+03:00'),
]

export const mockAudit = [
  { audit_log_id: 'l1', occurred_at: '2026-12-22T08:31:00+03:00', actor: 'dawit.a', action: 'Imported course registrations', record: 'Semester I, 2026/27' },
  { audit_log_id: 'l2', occurred_at: '2026-12-21T15:12:00+03:00', actor: 'dawit.a', action: 'Created account', record: 'robel.l' },
  { audit_log_id: 'l3', occurred_at: '2026-12-21T09:40:00+03:00', actor: 'hiwot.a', action: 'Added policy version', record: 'Stage One policy, version 2' },
  { audit_log_id: 'l4', occurred_at: '2026-12-18T11:05:00+03:00', actor: 'dawit.a', action: 'Changed role', record: 'tamirat.d' },
]

export const mockDepartments = [
  { code: 'CS', name: 'Computer Science' }, { code: 'IT', name: 'Information Technology' }, { code: 'IS', name: 'Information Systems' },
]
export const mockProgrammes = [
  { code: 'SAMPLE-CS', name: 'Sample programme (CS)', department_code: 'CS' },
  { code: 'SAMPLE-IT', name: 'Sample programme (IT)', department_code: 'IT' },
  { code: 'SAMPLE-IS', name: 'Sample programme (IS)', department_code: 'IS' },
]

export const mockImport = { file_name: 'registrations_2026_s1.csv', imported_at: '2026-12-22T08:31:00+03:00', accepted: 412, rejected: 6 }

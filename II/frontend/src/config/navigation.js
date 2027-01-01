import {
  Bell, BookOpen, CalendarClock, CalendarDays, ClipboardCheck, Compass, FileText, GraduationCap, History, LayoutDashboard,
  LineChart, ListChecks, Lightbulb, Link2, Network, Send, TrendingUp, Users, Table2,
  ListOrdered,
} from 'lucide-react'

// One entry per role, in the order of the v9 documentation (Chapter 4, Figure 4.13).
// Hiding a menu item is not authorization: Django must check every request.
export const WORKSPACES = [
  {
    role: 'student', label: 'Student', plural: 'Students', base: '/student',
    items: [
      { path: '/student/dashboard', label: 'Dashboard', icon: LayoutDashboard, about: 'Your semester at a glance.' },
      { path: '/student/academic-data', label: 'My Academic Data', icon: FileText, about: 'The courses, marks, grades, deadlines and external factors that you enter.' },
      { path: '/student/predictions', label: 'Predictions', icon: LineChart, about: 'Course-level and semester-level estimates with their risk indicators.' },
      { path: '/student/advice', label: 'Advice', icon: Lightbulb, about: 'Rule-based academic advice, with the reasons for it.' },
      { path: '/student/selection-advice', label: 'Selection Advice', icon: Compass, about: 'Advice on fields (first year) or departments (Pre-Engineering). It is advice only, not a placement decision.' },
      { path: '/student/history', label: 'History', icon: History, about: 'Your earlier predictions, advice and selection advice.' },
      { path: '/student/progress', label: 'Progress', icon: TrendingUp, about: 'Completed, failed, repeated and outstanding courses, and your GPA trend.' },
      { path: '/student/workload', label: 'Workload', icon: CalendarClock, about: 'Credit load, deadlines, and schedule conflicts.' },
      { path: '/student/study-plan', label: 'Study Plan', icon: ListChecks, about: 'Your study tasks and available time.' },
      { path: '/student/notifications', label: 'Notifications', icon: Bell, about: 'Warnings, advice, schedule changes and reminders.' },
    ],
  },
  {
    role: 'registrar', label: 'Registrar', plural: 'Registrars', base: '/registrar',
    items: [
      { path: '/registrar/academic-periods', label: 'Academic Periods', icon: CalendarDays, about: 'Semester dates and the last day to add or drop a course.' },
      { path: '/registrar/class-timetable', label: 'Class Timetable', icon: Table2, about: 'Class sessions, with the lecturer of each course and section.' },
      { path: '/registrar/exam-timetable', label: 'Examination Timetable', icon: ClipboardCheck, about: 'Examination dates and rooms.' },
      { path: '/registrar/entry-points', label: 'Past Entry Points', icon: ListOrdered, about: 'Lowest accepted points of earlier years for fields and departments.' },
      { path: '/registrar/publish', label: 'Publish Schedule', icon: Send, about: 'Check a schedule, preview it and publish it to students.' },
    ],
  },
  {
    role: 'lecturer', label: 'Lecturer', plural: 'Lecturers', base: '/lecturer',
    items: [
      { path: '/lecturer/courses', label: 'My Courses', icon: BookOpen, about: 'Sections listed under your name in the published class timetable.' },
      { path: '/lecturer/students', label: 'My Students', icon: Users, about: 'Students in the sections listed under your name.' },
      { path: '/lecturer/history', label: 'Prediction and Advice History', icon: History, about: 'Course-level predictions, risk indicators and advice for students in your courses.' },
    ],
  },
  {
    role: 'head', label: 'Department Head', plural: 'Department heads', base: '/department',
    items: [
      { path: '/department/curriculum', label: 'Curriculum', icon: GraduationCap, about: 'Curriculum versions of your department: draft, upload, publish.' },
      { path: '/department/courses', label: 'Courses and Prerequisites', icon: Network, about: 'Courses of the curriculum and the courses they depend on.' },
    ],
  },
]

export const workspaceFor = (role) => WORKSPACES.find((w) => w.role === role)
export const homePathFor = (role) => workspaceFor(role)?.items[0].path ?? '/login'

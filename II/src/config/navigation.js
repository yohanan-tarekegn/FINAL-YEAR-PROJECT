import {
  BarChart3, Bell, BookOpen, Building2, CalendarClock, ClipboardCheck, ClipboardList, Compass,
  FileText, FolderInput, Gauge, GraduationCap, LayoutDashboard, LineChart, ListChecks, MessagesSquare,
  Network, ScrollText, Settings, ShieldCheck, Stamp, TrendingUp, UserRound, Users, Wrench,
} from 'lucide-react'

// One entry per role. The order and names follow Chapter Four, Section 4.5 of the documentation.
// Hiding a menu item is not authorization: Django must check every request.
export const WORKSPACES = [
  {
    role: 'student', label: 'Student', plural: 'Students', base: '/student',
    items: [
      { path: '/student/dashboard', label: 'Dashboard', icon: LayoutDashboard, about: 'Your semester at a glance.' },
      { path: '/student/profile', label: 'My Profile', icon: UserRound, about: 'Your programme, department, and contact details.' },
      { path: '/student/records', label: 'Academic Records', icon: ScrollText, about: 'Registrations, results, and past attempts by semester.' },
      { path: '/student/courses', label: 'Courses', icon: BookOpen, about: 'Course details and verified prerequisites.' },
      { path: '/student/progress', label: 'Progress', icon: TrendingUp, about: 'Completed and remaining programme requirements.' },
      { path: '/student/workload', label: 'Workload', icon: CalendarClock, about: 'Credit load, deadlines, and schedule conflicts.' },
      { path: '/student/predictions', label: 'Predictions', icon: LineChart, about: 'Course-level and semester-level estimates.' },
      { path: '/student/advising', label: 'Advising', icon: MessagesSquare, about: 'Questions to your advisor and their guidance.' },
      { path: '/student/study-plan', label: 'Study Plan', icon: ListChecks, about: 'Your study tasks and available time.' },
      { path: '/student/selection', label: 'Selection Guidance', icon: Compass, about: 'Stage One fields and Stage Two Engineering programmes.' },
      { path: '/student/reports', label: 'Reports', icon: BarChart3, about: 'Progress reports you can view and export.' },
      { path: '/student/notifications', label: 'Notifications', icon: Bell, about: 'Warnings, recommendations, and reminders.' },
    ],
  },
  {
    role: 'lecturer', label: 'Lecturer', plural: 'Lecturers', base: '/lecturer',
    items: [
      { path: '/lecturer/dashboard', label: 'Dashboard', icon: LayoutDashboard, about: 'Your courses this semester.' },
      { path: '/lecturer/courses', label: 'Assigned Courses', icon: BookOpen, about: 'Course offerings assigned to you.' },
      { path: '/lecturer/classes', label: 'Class Lists', icon: Users, about: 'Students registered in your sections.' },
      { path: '/lecturer/assessments', label: 'Assessment Information', icon: ClipboardList, about: 'Assessments, weights, and scores.' },
      { path: '/lecturer/results', label: 'Permitted Results', icon: ScrollText, about: 'Results you are allowed to view.' },
      { path: '/lecturer/reports', label: 'Reports', icon: BarChart3, about: 'Course registration and performance summaries.' },
      { path: '/lecturer/notifications', label: 'Notifications', icon: Bell, about: 'Messages addressed to you.' },
    ],
  },
  {
    role: 'advisor', label: 'Academic Advisor', plural: 'Advisors', base: '/advisor',
    items: [
      { path: '/advisor/dashboard', label: 'Dashboard', icon: LayoutDashboard, about: 'Advisees who may need attention.' },
      { path: '/advisor/advisees', label: 'Advisees', icon: Users, about: 'Students assigned to you.' },
      { path: '/advisor/progress', label: 'Student Progress', icon: TrendingUp, about: 'Progress of each advisee.' },
      { path: '/advisor/predictions', label: 'Predictions', icon: LineChart, about: 'Estimates for your advisees.' },
      { path: '/advisor/workload', label: 'Workload', icon: CalendarClock, about: 'Credit load and conflicts of your advisees.' },
      { path: '/advisor/sessions', label: 'Advising Sessions', icon: MessagesSquare, about: 'Past and planned advising sessions.' },
      { path: '/advisor/recommendations', label: 'Recommendations', icon: ClipboardCheck, about: 'Guidance you have recorded.' },
      { path: '/advisor/reports', label: 'Reports', icon: BarChart3, about: 'Reports about your advisees.' },
      { path: '/advisor/notifications', label: 'Notifications', icon: Bell, about: 'Referrals and warnings.' },
    ],
  },
  {
    role: 'head', label: 'Department Head', plural: 'Department heads', base: '/department',
    items: [
      { path: '/department/dashboard', label: 'Department Dashboard', icon: LayoutDashboard, about: 'Department summary.' },
      { path: '/department/reports', label: 'Academic Reports', icon: BarChart3, about: 'Aggregated academic reports.' },
      { path: '/department/programmes', label: 'Programmes and Courses', icon: GraduationCap, about: 'Programme and course overview.' },
      { path: '/department/monitoring', label: 'Monitoring', icon: Gauge, about: 'Department-level performance trends.' },
    ],
  },
  {
    role: 'admin', label: 'System Administrator', plural: 'Administrators', base: '/admin',
    items: [
      { path: '/admin/accounts', label: 'User Accounts', icon: Users, about: 'Create, edit, and suspend accounts.' },
      { path: '/admin/roles', label: 'Roles and Permissions', icon: ShieldCheck, about: 'What each role can do.' },
      { path: '/admin/structure', label: 'Academic Structure', icon: Network, about: 'Departments, programmes, courses, and curricula.' },
      { path: '/admin/import', label: 'Data Import', icon: FolderInput, about: 'Load approved academic records from files.' },
      { path: '/admin/reports', label: 'Reports', icon: BarChart3, about: 'System and academic reports.' },
      { path: '/admin/configuration', label: 'System Configuration', icon: Settings, about: 'Controlled system settings.' },
      { path: '/admin/audit', label: 'Audit Logs', icon: FileText, about: 'Protected record of important actions.' },
    ],
  },
  {
    role: 'placement', label: 'Placement Personnel', plural: 'Placement staff', base: '/placement',
    items: [
      { path: '/placement/cycles', label: 'Placement Cycles', icon: CalendarClock, about: 'Selection cycles and their dates.' },
      { path: '/placement/fields', label: 'Field Catalogue', icon: Building2, about: 'Fields offered in Stage One.' },
      { path: '/placement/engineering', label: 'Engineering Options', icon: Wrench, about: 'Programmes offered in Stage Two.' },
      { path: '/placement/policies', label: 'Policy Versions', icon: ScrollText, about: 'Verified placement policies.' },
      { path: '/placement/evaluations', label: 'Eligibility Evaluations', icon: ClipboardCheck, about: 'Rule-based evaluations.' },
      { path: '/placement/decisions', label: 'Official Decisions', icon: Stamp, about: 'Decisions recorded by authorized personnel.' },
      { path: '/placement/reports', label: 'Reports', icon: BarChart3, about: 'Placement reports.' },
    ],
  },
]

export const workspaceFor = (role) => WORKSPACES.find((w) => w.role === role)
export const homePathFor = (role) => workspaceFor(role)?.items[0].path ?? '/login'

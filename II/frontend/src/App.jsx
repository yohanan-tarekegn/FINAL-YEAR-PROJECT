import { Navigate, Route, Routes } from 'react-router-dom'
import ProtectedRoute from './components/ProtectedRoute.jsx'
import AppShell from './layouts/AppShell.jsx'
import LandingPage from './pages/landing/LandingPage.jsx'
import LoginPage from './pages/auth/LoginPage.jsx'
import ForgotPasswordPage from './pages/auth/ForgotPasswordPage.jsx'
import ResetPasswordPage from './pages/auth/ResetPasswordPage.jsx'
import StudentDashboard from './pages/student/StudentDashboard.jsx'
import ProfilePage from './pages/student/ProfilePage.jsx'
import RecordsPage from './pages/student/RecordsPage.jsx'
import CoursesPage from './pages/student/CoursesPage.jsx'
import ProgressPage from './pages/student/ProgressPage.jsx'
import UserAccountsPage from './pages/admin/UserAccountsPage.jsx'
import RolesPage from './pages/admin/RolesPage.jsx'
import StructurePage from './pages/admin/StructurePage.jsx'
import ConfigurationPage from './pages/admin/ConfigurationPage.jsx'
import ImportPage from './pages/admin/ImportPage.jsx'
import LecturerDashboard from './pages/lecturer/LecturerDashboard.jsx'
import LecturerCoursesPage from './pages/lecturer/CoursesPage.jsx'
import ClassListsPage from './pages/lecturer/ClassListsPage.jsx'
import AssessmentsPage from './pages/lecturer/AssessmentsPage.jsx'
import LecturerResultsPage from './pages/lecturer/ResultsPage.jsx'
import AdvisingPage from './pages/student/AdvisingPage.jsx'
import AdvisorDashboard from './pages/advisor/AdvisorDashboard.jsx'
import AdviseesPage from './pages/advisor/AdviseesPage.jsx'
import StudentProgressPage from './pages/advisor/StudentProgressPage.jsx'
import SessionsPage from './pages/advisor/SessionsPage.jsx'
import RecommendationsPage from './pages/advisor/RecommendationsPage.jsx'
import WorkloadPage from './pages/student/WorkloadPage.jsx'
import AdvisorWorkloadPage from './pages/advisor/AdvisorWorkloadPage.jsx'
import NotificationsPage from './pages/NotificationsPage.jsx'
import StudyPlanPage from './pages/student/StudyPlanPage.jsx'
import PredictionsPage from './pages/student/PredictionsPage.jsx'
import AdvisorPredictionsPage from './pages/advisor/AdvisorPredictionsPage.jsx'
import { CyclesPage, DecisionsPage, EngineeringPage, EvaluationsPage, FieldsPage, PoliciesPage } from './pages/placement/PlacementPages.jsx'
import { DepartmentDashboard, DepartmentMonitoring, DepartmentProgrammes, DepartmentReports } from './pages/department/DepartmentPages.jsx'
import PlacementReportsPage from './pages/placement/PlacementReports.jsx'
import SelectionPage from './pages/student/SelectionPage.jsx'
import AuditPage from './pages/admin/AuditPage.jsx'
import NotBuiltPage from './pages/NotBuiltPage.jsx'
import NotFoundPage from './pages/NotFoundPage.jsx'
import { WORKSPACES } from './config/navigation.js'

// Pages that exist. Any menu item without an entry here shows NotBuiltPage.
// To add a page: build it in src/pages, then add its path here.
const PAGES = {
  '/student/dashboard': <StudentDashboard />,
  '/student/profile': <ProfilePage />,
  '/student/records': <RecordsPage />,
  '/student/courses': <CoursesPage />,
  '/student/progress': <ProgressPage />,
  '/admin/accounts': <UserAccountsPage />,
  '/admin/roles': <RolesPage />,
  '/admin/structure': <StructurePage />,
  '/admin/configuration': <ConfigurationPage />,
  '/admin/import': <ImportPage />,
  '/lecturer/dashboard': <LecturerDashboard />,
  '/lecturer/courses': <LecturerCoursesPage />,
  '/lecturer/classes': <ClassListsPage />,
  '/lecturer/assessments': <AssessmentsPage />,
  '/lecturer/results': <LecturerResultsPage />,
  '/student/advising': <AdvisingPage />,
  '/advisor/dashboard': <AdvisorDashboard />,
  '/advisor/advisees': <AdviseesPage />,
  '/advisor/progress': <StudentProgressPage />,
  '/advisor/sessions': <SessionsPage />,
  '/advisor/recommendations': <RecommendationsPage />,
  '/student/workload': <WorkloadPage />,
  '/advisor/workload': <AdvisorWorkloadPage />,
  '/student/notifications': <NotificationsPage />,
  '/lecturer/notifications': <NotificationsPage />,
  '/advisor/notifications': <NotificationsPage />,
  '/student/study-plan': <StudyPlanPage />,
  '/student/predictions': <PredictionsPage />,
  '/advisor/predictions': <AdvisorPredictionsPage />,
  '/student/selection': <SelectionPage />,
  '/placement/cycles': <CyclesPage />,
  '/placement/fields': <FieldsPage />,
  '/placement/engineering': <EngineeringPage />,
  '/placement/policies': <PoliciesPage />,
  '/placement/evaluations': <EvaluationsPage />,
  '/placement/decisions': <DecisionsPage />,
  '/department/dashboard': <DepartmentDashboard />,
  '/department/reports': <DepartmentReports />,
  '/department/programmes': <DepartmentProgrammes />,
  '/department/monitoring': <DepartmentMonitoring />,
  '/placement/reports': <PlacementReportsPage />,
  '/admin/audit': <AuditPage />,
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<LandingPage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/forgot-password" element={<ForgotPasswordPage />} />
      <Route path="/reset-password" element={<ResetPasswordPage />} />

      {WORKSPACES.map((ws) => (
        <Route key={ws.role} element={<ProtectedRoute role={ws.role} />}>
          <Route element={<AppShell workspace={ws} />}>
            <Route path={ws.base} element={<Navigate to={ws.items[0].path} replace />} />
            {ws.items.map((item) => (
              <Route
                key={item.path}
                path={item.path}
                element={PAGES[item.path] ?? <NotBuiltPage key={item.path} item={item} />}
              />
            ))}
          </Route>
        </Route>
      ))}

      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  )
}

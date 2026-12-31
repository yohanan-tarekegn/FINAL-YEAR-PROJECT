import { Navigate, Route, Routes } from 'react-router-dom'
import ProtectedRoute from './components/ProtectedRoute.jsx'
import AppShell from './layouts/AppShell.jsx'
import LandingPage from './pages/landing/LandingPage.jsx'
import LoginPage from './pages/auth/LoginPage.jsx'
import ForgotPasswordPage from './pages/auth/ForgotPasswordPage.jsx'
import ResetPasswordPage from './pages/auth/ResetPasswordPage.jsx'
import StudentDashboard from './pages/student/StudentDashboard.jsx'
import ProgressPage from './pages/student/ProgressPage.jsx'
import WorkloadPage from './pages/student/WorkloadPage.jsx'
import StudyPlanPage from './pages/student/StudyPlanPage.jsx'
import PredictionsPage from './pages/student/PredictionsPage.jsx'
import NotificationsPage from './pages/NotificationsPage.jsx'
import RegisterPage from './pages/auth/RegisterPage.jsx'
import VerifyEmailPage from './pages/auth/VerifyEmailPage.jsx'
import NotBuiltPage from './pages/NotBuiltPage.jsx'
import NotFoundPage from './pages/NotFoundPage.jsx'
import { WORKSPACES } from './config/navigation.js'

// Pages that exist. Any menu item without an entry here shows NotBuiltPage.
// To add a page: build it in src/pages, then add its path here.
const PAGES = {
  '/student/dashboard': <StudentDashboard />,
  '/student/predictions': <PredictionsPage />,
  '/student/progress': <ProgressPage />,
  '/student/workload': <WorkloadPage />,
  '/student/study-plan': <StudyPlanPage />,
  '/student/notifications': <NotificationsPage />,
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<LandingPage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/register" element={<RegisterPage />} />
      <Route path="/verify-email" element={<VerifyEmailPage />} />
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

import { Navigate, Outlet } from 'react-router-dom'
import { homePathFor } from '../config/navigation.js'
import { useAuth } from '../context/AuthContext.jsx'
import { Loading } from './ui.jsx'

export default function ProtectedRoute({ role }) {
  const { user, ready } = useAuth()
  if (!ready) return <Loading />
  if (!user) return <Navigate to="/login" replace />
  if (!(user.roles ?? [user.role]).includes(role)) return <Navigate to={homePathFor(user.role)} replace />
  return <Outlet />
}

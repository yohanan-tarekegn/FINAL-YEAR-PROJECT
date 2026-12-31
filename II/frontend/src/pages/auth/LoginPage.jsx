import { useState } from 'react'
import { Link, Navigate, useNavigate } from 'react-router-dom'
import { Brand, Button, Field, Loading, Message } from '../../components/ui.jsx'
import { USE_MOCK } from '../../config/env.js'
import { homePathFor } from '../../config/navigation.js'
import { useAuth } from '../../context/AuthContext.jsx'

export default function LoginPage() {
  const { user, ready, login, openPreview } = useAuth()
  const navigate = useNavigate()
  const [form, setForm] = useState({ email: '', password: '' })
  const [error, setError] = useState(null)
  const [busy, setBusy] = useState(false)

  if (!ready) return <Loading />
  if (user) return <Navigate to={homePathFor(user.role)} replace />

  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    setError(null)
    setBusy(true)
    try {
      navigate(homePathFor((await login(form.email.trim(), form.password)).role))
    } catch (err) {
      setError(err.message)
      setBusy(false)
    }
  }
  const preview = async (role) => navigate(homePathFor((await openPreview(role)).role))

  return (
    <main className="lone">
      <Brand size={56} />
      <form className="login" onSubmit={submit}>
        <h1>Log in</h1>
        {error && <Message>{error}</Message>}
        <Field label="Email address" name="email" type="email" autoComplete="email" required value={form.email} onChange={change} />
        <Field label="Password" name="password" type="password" autoComplete="current-password" required value={form.password} onChange={change} />
        <Button type="submit" disabled={busy}>{busy ? 'Logging in…' : 'Log in'}</Button>
        <p><Link to="/forgot-password">Forgot your password?</Link></p>
        <p>New student? <Link to="/register">Create your account</Link></p>
      </form>
      {USE_MOCK && (
        <div className="login__preview">
          <p>Preview mode, with sample data:</p>
          <div>{[['student', 'student'], ['registrar', 'registrar'], ['lecturer', 'lecturer'], ['head', 'department head']].map(([r, l]) => <Button key={r} variant="outline" onClick={() => preview(r)}>Open {l} workspace</Button>)}</div>
        </div>
      )}
    </main>
  )
}

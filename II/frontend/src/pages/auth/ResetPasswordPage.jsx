import { useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { Brand, Button, Field, Message } from '../../components/ui.jsx'
import { confirmPasswordReset } from '../../services/auth.js'

export default function ResetPasswordPage() {
  const [params] = useSearchParams()
  const uid = params.get('uid') ?? '', token = params.get('token') ?? ''
  const [form, setForm] = useState({ password: '', again: '' })
  const [error, setError] = useState(null)
  const [done, setDone] = useState(false)
  const [busy, setBusy] = useState(false)
  const submit = async (e) => {
    e.preventDefault()
    setError(null)
    if (form.password !== form.again) return setError('The two passwords are not the same.')
    setBusy(true)
    try { await confirmPasswordReset(uid, token, form.password); setDone(true) } catch (err) { setError(err.message) } finally { setBusy(false) }
  }
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  return (
    <main className="lone">
      <Brand size={56} />
      <form className="login" onSubmit={submit}>
        <h1>Choose a new password</h1>
        {!uid || !token ? <Message>This reset link is incomplete. <Link to="/forgot-password">Request a new one</Link>.</Message> : done ? (
          <Message tone="success">Your password has been changed. <Link to="/login">Log in</Link></Message>
        ) : (
          <>
            {error && <Message>{error}</Message>}
            <Field label="New password" name="password" type="password" autoComplete="new-password" required minLength={8} value={form.password} onChange={change} hint="At least 8 characters, not a common password." />
            <Field label="New password again" name="again" type="password" autoComplete="new-password" required value={form.again} onChange={change} />
            <Button type="submit" disabled={busy}>{busy ? 'Saving…' : 'Change password'}</Button>
          </>
        )}
      </form>
    </main>
  )
}

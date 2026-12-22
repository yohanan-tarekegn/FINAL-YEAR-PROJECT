import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Brand, Button, Field, Message } from '../../components/ui.jsx'
import { requestPasswordReset } from '../../services/auth.js'

export default function ForgotPasswordPage() {
  const [email, setEmail] = useState('')
  const [error, setError] = useState(null)
  const [done, setDone] = useState(null)
  const [busy, setBusy] = useState(false)
  const submit = async (e) => {
    e.preventDefault()
    setError(null)
    setBusy(true)
    try { setDone((await requestPasswordReset(email.trim())).detail) } catch (err) { setError(err.message) } finally { setBusy(false) }
  }
  return (
    <main className="lone">
      <Brand size={56} />
      <form className="login" onSubmit={submit}>
        <h1>Reset your password</h1>
        {done ? <Message tone="success">{done} The link works once and expires in one hour.</Message> : (
          <>
            <p>Enter the email address on your account. We will send you a link to choose a new password.</p>
            {error && <Message>{error}</Message>}
            <Field label="Email address" name="email" type="email" autoComplete="email" required value={email} onChange={(e) => setEmail(e.target.value)} />
            <Button type="submit" disabled={busy}>{busy ? 'Sending…' : 'Send reset link'}</Button>
          </>
        )}
        <p><Link to="/login">Back to log in</Link></p>
      </form>
    </main>
  )
}

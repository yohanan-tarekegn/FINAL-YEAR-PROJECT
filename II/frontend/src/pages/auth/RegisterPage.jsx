import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Brand, Button, Field, LoadError, Loading, Message } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getRegistrationNotice, registerStudent } from '../../services/auth.js'

const EMPTY = { full_name: '', email: '', student_number: '', admission_year: '', study_stage: '', password: '', again: '', accept_visibility: false }

// FR-01, FR-02: students register themselves. Staff accounts are created at setup, so there is no role choice here.
export default function RegisterPage() {
  const { data: notice, error: noticeError, loading, reload } = useAsync(getRegistrationNotice)
  const [form, setForm] = useState(EMPTY)
  const [error, setError] = useState(null)
  const [sent, setSent] = useState(null)
  const [busy, setBusy] = useState(false)

  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.type === 'checkbox' ? e.target.checked : e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    setError(null)
    if (form.password !== form.again) return setError('The two passwords are not the same.')
    setBusy(true)
    try {
      const { again, ...body } = form
      setSent((await registerStudent({ ...body, admission_year: Number(form.admission_year) })).detail)
    } catch (err) { setError(err.message) } finally { setBusy(false) }
  }

  return (
    <main className="lone">
      <Brand size={56} />
      <form className="login login--wide" onSubmit={submit}>
        <h1>Create a student account</h1>
        {sent ? (
          <>
            <Message tone="success">{sent}</Message>
            <p><Link to="/login">Back to log in</Link></p>
          </>
        ) : loading ? <Loading label="Loading" /> : noticeError ? <LoadError error={noticeError} onRetry={reload} /> : (
          <>
            {error && <Message>{error}</Message>}
            <Field label="Full name" name="full_name" autoComplete="name" required value={form.full_name} onChange={change} />
            <Field label="Email address" name="email" type="email" autoComplete="email" required value={form.email} onChange={change} hint="We send a verification link to this address. You log in with it." />
            <Field label="Student number" name="student_number" required value={form.student_number} onChange={change} />
            <Field label="Admission year" name="admission_year" type="number" inputMode="numeric" min="1990" required value={form.admission_year} onChange={change} />
            <Field label="Where are you in your studies?" name="study_stage" as="select" required value={form.study_stage} onChange={change}>
              <option value="" disabled>Choose one</option>
              {notice.study_stages.map((s) => <option key={s.value} value={s.value}>{s.label}</option>)}
            </Field>
            <Field label="Password" name="password" type="password" autoComplete="new-password" required minLength={8} value={form.password} onChange={change} hint="At least 8 characters, not a common password." />
            <Field label="Password again" name="again" type="password" autoComplete="new-password" required value={form.again} onChange={change} />
            <fieldset className="notice">
              <legend>{notice.title}</legend>
              <ul>{notice.items.map((i) => <li key={i}>{i}</li>)}</ul>
              <label className="check"><input type="checkbox" name="accept_visibility" checked={form.accept_visibility} onChange={change} required /> I have read this and I accept it.</label>
            </fieldset>
            <Button type="submit" disabled={busy}>{busy ? 'Creating…' : 'Create account'}</Button>
            <p>Already registered? <Link to="/login">Log in</Link></p>
          </>
        )}
      </form>
    </main>
  )
}

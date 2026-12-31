import { useEffect, useRef, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { Brand, Button, Field, Loading, Message } from '../../components/ui.jsx'
import { resendVerification, verifyEmail } from '../../services/auth.js'

export default function VerifyEmailPage() {
  const [params] = useSearchParams()
  const uid = params.get('uid') ?? '', token = params.get('token') ?? ''
  const [state, setState] = useState(uid && token ? { status: 'working' } : { status: 'failed', message: 'This verification link is incomplete.' })
  const [email, setEmail] = useState('')
  const [resent, setResent] = useState(null)
  const started = useRef(false)

  useEffect(() => {
    if (!uid || !token || started.current) return
    started.current = true // the link works once; do not call it twice in development double-renders
    verifyEmail(uid, token).then(
      (r) => setState({ status: 'done', message: r.detail }),
      (e) => setState({ status: 'failed', message: e.message }),
    )
  }, [uid, token])

  const resend = async (e) => {
    e.preventDefault()
    try { setResent((await resendVerification(email.trim())).detail) } catch (err) { setResent(err.message) }
  }

  return (
    <main className="lone">
      <Brand size={56} />
      <div className="login">
        <h1>Verify your email</h1>
        {state.status === 'working' && <Loading label="Checking your link" />}
        {state.status === 'done' && <><Message tone="success">{state.message}</Message><p><Link to="/login">Log in</Link></p></>}
        {state.status === 'failed' && (
          <>
            <Message>{state.message}</Message>
            <form onSubmit={resend} className="login">
              <Field label="Email address" type="email" required value={email} onChange={(e) => setEmail(e.target.value)} />
              <Button type="submit" variant="outline">Send a new link</Button>
              {resent && <p role="status">{resent}</p>}
            </form>
          </>
        )}
      </div>
    </main>
  )
}

import { useEffect, useId, useRef } from 'react'
import { Link } from 'react-router-dom'
import { CircleAlert, X } from 'lucide-react'
import logo from '../assets/hu-logo.png'

const cx = (...c) => c.filter(Boolean).join(' ')

export function Brand({ to = '/', size = 44, inverse }) {
  return (
    <Link to={to} className={cx('brand', inverse && 'brand--inverse')}>
      <img src={logo} width={size} height={size} alt="Hawassa University" />
      <span className="brand__text"><strong>Academic Intelligence</strong><span>Hawassa University</span></span>
    </Link>
  )
}

export function Button({ as: Tag = 'button', variant = 'primary', size, icon: Icon, className, children, ...rest }) {
  return (
    <Tag className={cx('btn', `btn--${variant}`, size && `btn--${size}`, className)} {...(Tag === 'button' && !rest.type ? { type: 'button' } : {})} {...rest}>
      {Icon && <Icon size={18} aria-hidden="true" />}{children}
    </Tag>
  )
}

// estimate: dashed frame, used for every model output so it never looks like a result the student entered.
export function Panel({ title, note, action, estimate, className, children }) {
  return (
    <section className={cx('panel', estimate && 'panel--estimate', className)}>
      {(title || action) && (
        <header className="panel__head">
          <div><h2>{title}</h2>{note && <p>{note}</p>}</div>
          {action}
        </header>
      )}
      {children}
    </section>
  )
}

export function Tag({ tone = 'neutral', children }) {
  return <span className={`tag tag--${tone}`}>{children}</span>
}

export function Meter({ parts, max, label }) {
  return (
    <div className="meter" role="img" aria-label={label}>
      {parts.map((p) => <span key={p.tone} className={`meter__part meter__part--${p.tone}`} style={{ width: `${(p.value / max) * 100}%` }} />)}
    </div>
  )
}

export function Field({ label, hint, error, as: Input = 'input', children, ...rest }) {
  const id = useId()
  return (
    <div className="field">
      <label htmlFor={id}>{label}</label>
      <Input id={id} aria-invalid={error ? true : undefined} aria-describedby={error || hint ? `${id}-d` : undefined} {...rest}>{children}</Input>
      {(error || hint) && <p id={`${id}-d`} className={error ? 'field__error' : 'field__hint'}>{error || hint}</p>}
    </div>
  )
}

// Lists come a page at a time (NFR-08). Shows nothing when everything fits on one page.
export function Pager({ paging, onPage }) {
  if (!paging || paging.pages <= 1) return null
  return (
    <nav className="pager no-print" aria-label="Pages" style={{ display: 'flex', gap: 12, alignItems: 'center', marginTop: 12 }}>
      <Button variant="outline" disabled={paging.page <= 1} onClick={() => onPage(paging.page - 1)}>Previous</Button>
      <span>Page {paging.page} of {paging.pages} ({paging.total} in all)</span>
      <Button variant="outline" disabled={paging.page >= paging.pages} onClick={() => onPage(paging.page + 1)}>Next</Button>
    </nav>
  )
}

export function Message({ tone = 'error', children, action }) {
  return <div className={`message message--${tone}`} role={tone === 'error' ? 'alert' : 'status'}><CircleAlert size={18} aria-hidden="true" /><span>{children}</span>{action}</div>
}

export function PageHead({ title, note, action }) {
  return <header className="page-head"><div><h1>{title}</h1>{note && <p>{note}</p>}</div>{action}</header>
}

export function Loading({ label = 'Loading' }) {
  return <p className="loading" role="status">{label}…</p>
}

export function LoadError({ error, onRetry }) {
  return <Message action={<Button variant="quiet" size="sm" onClick={onRetry}>Try again</Button>}>{error.message}</Message>
}

export function Dialog({ title, onClose, children }) {
  const ref = useRef(null)
  const id = useId()
  useEffect(() => {
    const el = ref.current
    if (!el.open) el.showModal()
    return () => el.close()
  }, [])
  return (
    <dialog ref={ref} className="dialog" aria-labelledby={id} onCancel={(e) => { e.preventDefault(); onClose() }}>
      <header className="dialog__head"><h2 id={id}>{title}</h2><button type="button" className="icon-btn" aria-label="Close" onClick={onClose}><X size={20} /></button></header>
      {children}
    </dialog>
  )
}

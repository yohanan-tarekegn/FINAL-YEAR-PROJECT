import { useEffect, useState } from 'react'
import { Link, NavLink, Outlet, useLocation, useNavigate } from 'react-router-dom'
import { Bell, ChevronDown, LogOut, Menu, X } from 'lucide-react'
import { Brand } from '../components/ui.jsx'
import { USE_MOCK } from '../config/env.js'
import { useAuth } from '../context/AuthContext.jsx'

const initials = (name) => name.split(' ').map((w) => w[0]).slice(0, 2).join('')

export default function AppShell({ workspace }) {
  const { user, logout } = useAuth()
  const { pathname } = useLocation()
  const navigate = useNavigate()
  const [navOpen, setNavOpen] = useState(false)
  const [menuOpen, setMenuOpen] = useState(false)

  useEffect(() => {
    setNavOpen(false)
    setMenuOpen(false)
    window.scrollTo(0, 0)
    const item = workspace.items.find((i) => i.path === pathname)
    document.title = `${item?.label ?? workspace.label} | Academic Intelligence`
  }, [pathname, workspace])

  useEffect(() => {
    const onKey = (e) => { if (e.key === 'Escape') { setNavOpen(false); setMenuOpen(false) } }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [])

  const profile = workspace.items.find((i) => i.path.endsWith('/profile'))
  const notifications = workspace.items.find((i) => i.path.endsWith('/notifications'))

  return (
    <div className="shell">
      <a className="skip-link" href="#main">Skip to content</a>
      <aside className={`sidebar ${navOpen ? 'is-open' : ''}`}>
        <div className="sidebar__brand">
          <Brand to={workspace.items[0].path} inverse size={48} />
          <button type="button" className="icon-btn icon-btn--inverse sidebar__close" aria-label="Close menu" onClick={() => setNavOpen(false)}><X size={22} /></button>
        </div>
        <nav aria-label="Main">
          {workspace.items.map(({ path, label, icon: Icon }) => (
            <NavLink key={path} to={path} className="sidebar__link"><Icon size={19} aria-hidden="true" />{label}</NavLink>
          ))}
        </nav>
      </aside>
      {navOpen && <div className="scrim" onClick={() => setNavOpen(false)} />}

      <div className="shell__main">
        <header className="topbar">
          <button type="button" className="icon-btn topbar__menu" aria-label="Open menu" aria-expanded={navOpen} onClick={() => setNavOpen(true)}><Menu size={22} /></button>
          <p className="topbar__context"><span className="topbar__role">{workspace.label}</span>{USE_MOCK && <span className="sample-flag">Sample data</span>}</p>
          {notifications && (
            <Link to={notifications.path} className="icon-btn" aria-label={`Notifications, ${user.unread_notifications} unread`}>
              <Bell size={21} />{user.unread_notifications > 0 && <span className="count">{user.unread_notifications}</span>}
            </Link>
          )}
          <div className="user-menu" onBlur={(e) => { if (!e.currentTarget.contains(e.relatedTarget)) setMenuOpen(false) }}>
            <button type="button" className="user-menu__btn" aria-expanded={menuOpen} onClick={() => setMenuOpen((o) => !o)}>
              <span className="avatar" aria-hidden="true">{initials(user.full_name)}</span><span className="user-menu__name">{user.full_name}</span><ChevronDown size={17} aria-hidden="true" />
            </button>
            {menuOpen && (
              <div className="user-menu__list">
                {profile && <Link to={profile.path}><profile.icon size={18} aria-hidden="true" />{profile.label}</Link>}
                <button type="button" onClick={async () => { await logout(); navigate('/login') }}><LogOut size={18} aria-hidden="true" />Log out</button>
              </div>
            )}
          </div>
        </header>
        <main id="main" className="content"><Outlet /></main>
      </div>
    </div>
  )
}

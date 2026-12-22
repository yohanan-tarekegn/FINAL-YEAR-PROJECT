import { createContext, useContext, useEffect, useMemo, useState } from 'react'
import * as auth from '../services/auth.js'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [ready, setReady] = useState(false)

  useEffect(() => {
    auth.getCurrentUser().then(setUser, () => setUser(null)).finally(() => setReady(true))
  }, [])

  const value = useMemo(() => {
    const keep = (u) => { setUser(u); return u }
    return {
      user,
      ready,
      login: async (username, password) => keep(await auth.login(username, password)),
      openPreview: async (role) => keep(await auth.openPreview(role)),
      logout: async () => { await auth.logout(); setUser(null) },
    }
  }, [user, ready])

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export const useAuth = () => useContext(AuthContext)

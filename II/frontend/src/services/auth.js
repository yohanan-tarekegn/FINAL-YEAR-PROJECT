import { USE_MOCK } from '../config/env.js'
import { mockUsers } from '../mocks/users.js'
import { ApiError, request } from './http.js'

const KEY = 'preview-role'
const store = {
  get: () => { try { return sessionStorage.getItem(KEY) } catch { return null } },
  set: (v) => { try { sessionStorage.setItem(KEY, v) } catch { /* storage unavailable */ } },
  clear: () => { try { sessionStorage.removeItem(KEY) } catch { /* storage unavailable */ } },
}

export async function getCurrentUser() {
  if (USE_MOCK) return mockUsers[store.get()] ?? null
  try {
    return await request('/auth/me/')
  } catch (e) {
    if (e.status === 401 || e.status === 403) return null
    throw e
  }
}

export async function login(email, password) {
  if (USE_MOCK) {
    throw new ApiError('Accounts are not connected in preview mode. Open a preview workspace below.', 401)
  }
  // Sets the csrftoken cookie before the first POST.
  await request('/auth/csrf/')
  return request('/auth/login/', { method: 'POST', body: { email, password } })
}

export async function openPreview(role) {
  store.set(role)
  return mockUsers[role]
}

export async function logout() {
  if (USE_MOCK) return store.clear()
  return request('/auth/logout/', { method: 'POST' })
}

export async function requestPasswordReset(email) {
  if (USE_MOCK) throw new ApiError('Password reset needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)
  await request('/auth/csrf/')
  return request('/auth/password-reset/', { method: 'POST', body: { email } })
}

export async function confirmPasswordReset(uid, token, password) {
  if (USE_MOCK) throw new ApiError('Password reset needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)
  await request('/auth/csrf/')
  return request('/auth/password-reset/confirm/', { method: 'POST', body: { uid, token, password } })
}

export const getRegistrationNotice = async () => {
  if (USE_MOCK) throw new ApiError('Registration needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)
  return request('/auth/registration-notice/')
}

export async function registerStudent(form) {
  if (USE_MOCK) throw new ApiError('Registration needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)
  await request('/auth/csrf/')
  return request('/auth/register/', { method: 'POST', body: form })
}

export async function verifyEmail(uid, token) {
  if (USE_MOCK) throw new ApiError('Verification needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)
  await request('/auth/csrf/')
  return request('/auth/verify-email/', { method: 'POST', body: { uid, token } })
}

export async function resendVerification(email) {
  if (USE_MOCK) throw new ApiError('Verification needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)
  await request('/auth/csrf/')
  return request('/auth/resend-verification/', { method: 'POST', body: { email } })
}

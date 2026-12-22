import { USE_MOCK } from '../config/env.js'
import { mockAccounts, mockAudit, mockDepartments, mockImport, mockProgrammes } from '../mocks/adminAccounts.js'
import { ApiError, request } from './http.js'

// In-memory copy, so changes made in preview mode last until the page is reloaded.
let accounts = structuredClone(mockAccounts)
let audit = structuredClone(mockAudit)
const log = (action, record) => {
  audit = [{ audit_log_id: crypto.randomUUID(), occurred_at: new Date().toISOString(), actor: 'dawit.a', action, record }, ...audit]
}

export async function getAccountsOverview() {
  if (USE_MOCK) return { accounts: structuredClone(accounts), audit: audit.slice(0, 5), last_import: mockImport, departments: mockDepartments, programmes: mockProgrammes }
  return request('/admin/accounts/overview/')
}

// `form` uses codes (department_code, programme_code), the same fields the API takes. Never log it: it holds a password.
export async function saveAccount(form) {
  const { user_id, ...fields } = form
  if (!USE_MOCK) {
    return user_id
      ? request(`/admin/accounts/${user_id}/`, { method: 'PATCH', body: fields })
      : request('/admin/accounts/', { method: 'POST', body: fields })
  }
  if (accounts.some((a) => a.username === fields.username && a.user_id !== user_id)) {
    throw new ApiError('That username is already in use. Choose another.', 400)
  }
  const code = fields.department_code ?? mockProgrammes.find((p) => p.code === fields.programme_code)?.department_code
  const department = mockDepartments.find((d) => d.code === code)?.name ?? null
  const { password, ...shown } = fields // eslint-disable-line no-unused-vars
  if (user_id) {
    accounts = accounts.map((a) => (a.user_id === user_id ? { ...a, ...shown, department } : a))
    log('Updated account', fields.username)
  } else {
    accounts = [{ ...shown, department, user_id: crypto.randomUUID(), account_status: 'active', last_login: null }, ...accounts]
    log('Created account', fields.username)
  }
}

export async function setAccountStatus(account, account_status) {
  if (!USE_MOCK) return request(`/admin/accounts/${account.user_id}/`, { method: 'PATCH', body: { account_status } })
  accounts = accounts.map((a) => (a.user_id === account.user_id ? { ...a, account_status } : a))
  log(account_status === 'suspended' ? 'Suspended account' : 'Activated account', account.username)
}

export async function sendResetLink(account) {
  if (USE_MOCK) throw new ApiError('Sending email needs the Django backend. Set VITE_USE_MOCK=false in .env.', 0)
  return request(`/admin/accounts/${account.user_id}/send-reset/`, { method: 'POST', body: {} })
}

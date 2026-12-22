const d = (opts) => new Intl.DateTimeFormat('en-GB', { timeZone: 'Africa/Addis_Ababa', ...opts })
export const formatDate = (iso) => d({ day: 'numeric', month: 'short', year: 'numeric' }).format(new Date(iso))
export const formatDateTime = (iso) => d({ day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }).format(new Date(iso))
export const formatDay = (iso) => ({
  day: d({ day: 'numeric' }).format(new Date(iso)),
  month: d({ month: 'short' }).format(new Date(iso)),
})

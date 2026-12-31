import { useCallback, useState } from 'react'
import { Button, LoadError, Loading, PageHead, Pager, Panel, Tag } from '../components/ui.jsx'
import { formatDateTime } from '../config/format.js'
import { useAsync } from '../hooks/useAsync.js'
import { getNotifications, markAllRead, markRead } from '../services/studentTools.js'

const TYPE = { warning: 'Warning', advice: 'Advice', schedule: 'Schedule', reminder: 'Reminder' }

export default function NotificationsPage() {
  const [page, setPage] = useState(1)
  const { data, error, loading, reload } = useAsync(useCallback(() => getNotifications(page), [page]))
  const [problem, setProblem] = useState(null)
  if (loading) return <Loading label="Loading notifications" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const act = async (fn) => { setProblem(null); try { await fn(); await reload() } catch (e) { setProblem(e.message) } }
  return (
    <>
      <PageHead title="Notifications" note="Messages addressed to you. Only you can see them."
        action={data.unread > 0 && <Button variant="outline" onClick={() => act(markAllRead)}>Mark all as read</Button>} />
      {problem && <p role="alert">{problem}</p>}
      <Panel>
        {data.notifications.length === 0 ? <p className="muted">You have no notifications.</p> : (
          <ul className="notifications">
            {data.notifications.map((n) => (
              <li key={n.notification_id} className={n.read ? 'is-read' : 'is-unread'}>
                <div><Tag tone="neutral">{TYPE[n.notification_type] ?? n.notification_type}</Tag> {!n.read && <Tag tone="warning">New</Tag>}<p>{n.message}</p><p className="muted">{formatDateTime(n.created_at)}</p></div>
                {!n.read && <Button variant="quiet" size="sm" onClick={() => act(() => markRead(n.notification_id))}>Mark as read</Button>}
              </li>
            ))}
          </ul>
        )}
        <Pager paging={data.paging} onPage={setPage} />
      </Panel>
    </>
  )
}

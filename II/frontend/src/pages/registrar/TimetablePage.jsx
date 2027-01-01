import { useState } from 'react'
import { Plus } from 'lucide-react'
import UploadPanel from '../../components/UploadPanel.jsx'
import { Button, Field, LoadError, Loading, Message, PageHead, Pager, Panel, Tag } from '../../components/ui.jsx'
import { API_BASE } from '../../config/env.js'
import { formatDateTime } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { addEvent, deleteEvent, getEvents, getPeriods, uploadEvents } from '../../services/registrar.js'
import { useCallback } from 'react'

const COPY = {
  class: { title: 'Class Timetable', note: 'Class sessions, with the lecturer of each course and section. Publishing the schedule creates the course offerings and gives each lecturer access to the listed sections.', add: 'Add class session' },
  examination: { title: 'Examination Timetable', note: 'Examination dates, times and rooms. Enter the class timetable first: an examination belongs to a section in it.', add: 'Add examination' },
}

function Timetable({ period, kind }) {
  const [page, setPage] = useState(1)
  const load = useCallback(() => getEvents(period.id, kind, page), [period.id, kind, page])
  const { data, error, loading, reload } = useAsync(load)
  const [form, setForm] = useState({ course_code: '', section: '', lecturer_email: '', starts_at: '', ends_at: '', room: '' })
  const [notice, setNotice] = useState(null)
  const [problem, setProblem] = useState(null)
  if (loading) return <Loading label="Loading timetable" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const locked = period.status === 'closed'
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const pick = (e) => {
    const o = data.offerings.find((x) => x.id === e.target.value)
    setForm((f) => ({ ...f, course_code: o?.course_code ?? '', section: o?.section ?? '' }))
  }
  const submit = async (e) => {
    e.preventDefault(); setProblem(null); setNotice(null)
    try { await addEvent(period.id, { ...form, event_type: kind }); setNotice('Added.'); await reload() } catch (err) { setProblem(err.message) }
  }
  const remove = async (id) => { try { await deleteEvent(id); await reload() } catch (err) { setProblem(err.message) } }
  return (
    <>
      {notice && <Message tone="success">{notice}</Message>}
      {problem && <Message>{problem}</Message>}
      {!locked && (
        <Panel title={COPY[kind].add} note="Times are in Ethiopian local time.">
          <form onSubmit={submit} className="form-row">
            {kind === 'class' ? (<>
              <Field label="Course code" name="course_code" required maxLength={20} value={form.course_code} onChange={change} />
              <Field label="Section" name="section" required maxLength={10} value={form.section} onChange={change} />
              <Field label="Lecturer (email address)" name="lecturer_email" type="email" required value={form.lecturer_email} onChange={change} />
            </>) : (
              <Field as="select" label="Course and section" required value={data.offerings.find((o) => o.course_code === form.course_code && o.section === form.section)?.id ?? ''} onChange={pick}>
                <option value="">Choose…</option>{data.offerings.map((o) => <option key={o.id} value={o.id}>{o.label}</option>)}
              </Field>
            )}
            <Field label="Starts" name="starts_at" type="datetime-local" required value={form.starts_at} onChange={change} />
            <Field label="Ends" name="ends_at" type="datetime-local" required value={form.ends_at} onChange={change} />
            <Field label="Room (optional)" name="room" maxLength={40} value={form.room} onChange={change} />
            <Button type="submit" icon={Plus}>Add</Button>
          </form>
        </Panel>
      )}
      {!locked && (
        <UploadPanel title="Upload a file" note="A file with any error saves nothing; every problem is listed with its row." templateHref={`${API_BASE}/registrar/schedule-template/`}
          send={(file, mode) => uploadEvents(period.id, file, kind, mode)} confirmLabel="Save all rows"
          columns={[['course_code', 'Course'], ['section', 'Section'], ...(kind === 'class' ? [['lecturer_email', 'Lecturer']] : []), ['starts_at', 'Starts'], ['ends_at', 'Ends'], ['room', 'Room']]}
          onDone={async (out) => { setNotice(`${out.count} row(s) saved.`); await reload() }} />
      )}
      <Panel title={`${COPY[kind].title}, ${period.label}`}>
        {data.events.length === 0 ? <p className="muted">Nothing entered yet.</p> : (
          <div className="table-scroll"><table className="table">
            <thead><tr><th>Course</th><th>Section</th>{kind === 'class' && <th>Lecturer</th>}<th>Starts</th><th>Ends</th><th>Room</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>{data.events.map((ev) => (
              <tr key={ev.id}><td><strong>{ev.course_code}</strong></td><td>{ev.section}</td>{kind === 'class' && <td>{ev.lecturer_email || <span className="muted">Not named</span>}</td>}<td>{formatDateTime(ev.starts_at)}</td><td>{formatDateTime(ev.ends_at)}</td><td>{ev.room || '-'}</td>
                <td>{!locked && <Button variant="quiet" size="sm" onClick={() => remove(ev.id)}>Remove</Button>}</td></tr>
            ))}</tbody>
          </table></div>
        )}
        <Pager paging={data.paging} onPage={setPage} />
      </Panel>
    </>
  )
}

export default function TimetablePage({ kind }) {
  const { data, error, loading, reload } = useAsync(getPeriods)
  const [chosen, setChosen] = useState(null)
  if (loading) return <Loading label="Loading semesters" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const usable = data.periods.filter((p) => p.status !== 'closed')
  const period = usable.find((p) => p.id === chosen) ?? usable[0]
  return (
    <>
      <PageHead title={COPY[kind].title} note={COPY[kind].note} />
      {!period ? <Panel><p className="muted">There is no open semester. Add one under Academic Periods first.</p></Panel> : (
        <>
          <Panel>
            <div className="form-row">
              <Field as="select" label="Semester" value={period.id} onChange={(e) => setChosen(e.target.value)}>
                {usable.map((p) => <option key={p.id} value={p.id}>{p.label} ({p.status})</option>)}
              </Field>
              {period.status === 'published' && <Tag tone="good">Published: changes are visible to students at once</Tag>}
            </div>
          </Panel>
          <Timetable key={period.id + kind} period={period} kind={kind} />
        </>
      )}
    </>
  )
}

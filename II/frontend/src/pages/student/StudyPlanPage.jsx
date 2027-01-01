import { useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDate, formatDateTime } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { addStudyItem, editStudyItem, getStudyPlan, saveAvailability } from '../../services/studentTools.js'

const DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
// Mirrors the task lifecycle the server enforces (Figure 4.4).
const NEXT = {
  not_started: [['in_progress', 'Start'], ['cancelled', 'Cancel']],
  in_progress: [['completed', 'Mark done'], ['deferred', 'Defer'], ['cancelled', 'Cancel']],
  deferred: [['in_progress', 'Resume'], ['not_started', 'Reset']],
  completed: [], cancelled: [],
}
const TONE = { not_started: 'neutral', in_progress: 'warning', deferred: 'neutral', completed: 'good', cancelled: 'neutral' }
const hours = (m) => `${Math.floor(m / 60)} h ${m % 60} min`

const localInput = (d) => { const x = new Date(d); x.setMinutes(x.getMinutes() - x.getTimezoneOffset()); return x.toISOString().slice(0, 16) }

function ItemForm({ item, courses, preset, onClose, onSaved }) {
  const [form, setForm] = useState({
    task: item?.task ?? preset?.task ?? '', student_course: item?.student_course_id ?? preset?.student_course_id ?? '',
    planned_start: localInput(item?.planned_start ?? new Date()), duration_minutes: item?.duration_minutes ?? '',
  })
  const [error, setError] = useState(null)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    const body = { task: form.task, student_course: form.student_course || null, planned_start: new Date(form.planned_start).toISOString(), duration_minutes: Number(form.duration_minutes) }
    try { if (item) await editStudyItem(item.study_plan_item_id, body); else await addStudyItem(body); await onSaved(item ? 'Task updated.' : 'Task added.') } catch (err) { setError(err.message) }
  }
  return (
    <Dialog title={item ? 'Edit task' : 'Add study task'} onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        <Field label="Task" name="task" required maxLength="200" value={form.task} onChange={change} />
        <Field as="select" label="Course (optional)" name="student_course" value={form.student_course} onChange={change}>
          <option value="">None</option>{courses.map((c) => <option key={c.student_course_id} value={c.student_course_id}>{c.label}</option>)}
        </Field>
        <Field label="Planned start" name="planned_start" type="datetime-local" required value={form.planned_start} onChange={change} />
        <Field label="Length in minutes" name="duration_minutes" type="number" min="1" max="1440" required value={form.duration_minutes} onChange={change} />
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">Save</Button></div>
      </form>
    </Dialog>
  )
}

function AvailabilityForm({ slots, resting, onClose, onSaved }) {
  const [rows, setRows] = useState(slots.length ? slots : [])
  const [rest, setRest] = useState(resting ?? '')
  const [error, setError] = useState(null)
  const set = (i, key, v) => setRows((r) => r.map((x, j) => (j === i ? { ...x, [key]: v } : x)))
  const submit = async (e) => {
    e.preventDefault()
    try { await saveAvailability(rows.map((r) => ({ ...r, day_of_week: Number(r.day_of_week) })), rest === '' ? null : rest); await onSaved('Available study time saved.') } catch (err) { setError(err.message) }
  }
  return (
    <Dialog title="Available study time" onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        <Field label="Hours of rest you need each day" type="number" min="0" max="12" step="0.5" value={rest} onChange={(e) => setRest(e.target.value)} hint="Kept free in the plan. It is never used for predictions." />
        {rows.length === 0 && <p className="muted">No slots yet. Add the weekly times when you can study.</p>}
        {rows.map((r, i) => (
          <div key={i} className="slot-row">
            <select aria-label="Day" value={r.day_of_week} onChange={(e) => set(i, 'day_of_week', e.target.value)}>{DAYS.map((d, n) => <option key={d} value={n + 1}>{d}</option>)}</select>
            <input aria-label="From" type="time" required value={r.start_time} onChange={(e) => set(i, 'start_time', e.target.value)} />
            <input aria-label="To" type="time" required value={r.end_time} onChange={(e) => set(i, 'end_time', e.target.value)} />
            <Button variant="quiet" size="sm" onClick={() => setRows((x) => x.filter((_, j) => j !== i))}>Remove</Button>
          </div>
        ))}
        <Button variant="outline" onClick={() => setRows((r) => [...r, { day_of_week: 1, start_time: '18:00', end_time: '20:00' }])}>Add a slot</Button>
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">Save</Button></div>
      </form>
    </Dialog>
  )
}

export default function StudyPlanPage() {
  const { data, error, loading, reload } = useAsync(getStudyPlan)
  const [dialog, setDialog] = useState(null)
  const [notice, setNotice] = useState(null)
  const [problem, setProblem] = useState(null)
  if (loading) return <Loading label="Loading study plan" />
  if (error) return <LoadError error={error} onRetry={reload} />
  if (!data.eligible) return <><PageHead title="Study Plan" /><Panel><p className="muted">Study planning is not enabled for your department.</p></Panel></>
  if (!data.period) return <><PageHead title="Study Plan" /><Panel><p className="muted">There is no open academic period to plan for.</p></Panel></>
  const done = async (text) => { setDialog(null); await reload(); setNotice(text) }
  const move = async (item, status) => { setProblem(null); try { await editStudyItem(item.study_plan_item_id, { item_status: status }); await reload() } catch (e) { setProblem(e.message) } }
  const days = data.schedule.reduce((acc, b) => { (acc[b.date] ||= []).push(b); return acc }, {})
  const outstanding = new Set(data.outstanding)

  return (
    <>
      <PageHead title="Study Plan" note={`Your tasks and available study time for ${data.period.label}.`}
        action={<Button icon={Plus} onClick={() => setDialog({ type: 'item' })}>Add task</Button>} />
      {notice && <Message tone="success">{notice}</Message>}
      {problem && <Message>{problem}</Message>}
      {data.problems.length > 0 && (
        <Panel title="Things to fix in your plan">
          <ul>{data.problems.map((p, i) => <li key={i}>{p.message}</li>)}</ul>
          {data.overloaded_periods.map((o) => <Message key={o.due_date} tone="error">By {formatDate(o.due_date)} you need {hours(o.required_minutes)} but have {hours(o.available_minutes)} available: {hours(o.shortfall_minutes)} short.</Message>)}
        </Panel>
      )}
      {data.notes?.map((n) => <Message key={n} tone="info">{n}</Message>)}
      {data.suggestions.length > 0 && (
        <Panel title="Suggested tasks" note="Upcoming assessments without a study task.">
          <ul className="suggestions">{data.suggestions.map((s) => (
            <li key={s.student_course_id + s.due_date}><span>{s.reason}</span><Button variant="outline" size="sm" onClick={() => setDialog({ type: 'item', preset: s })}>Add task</Button></li>
          ))}</ul>
        </Panel>
      )}
      <Panel title="Tasks" note={`${outstanding.size} outstanding`}>
        {data.items.length === 0 ? <p className="muted">No tasks yet. Add one to start your plan.</p> : (
          <table className="table table--stack">
            <thead><tr><th>Task</th><th>Course</th><th>Planned start</th><th>Length</th><th>Status</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>{data.items.map((i) => (
              <tr key={i.study_plan_item_id}>
                <td data-label="Task">{i.task}</td><td data-label="Course">{i.course_code ?? <span className="muted">None</span>}</td>
                <td data-label="Planned start">{formatDateTime(i.planned_start)}</td>
                <td data-label="Length">{i.duration_minutes} min</td>
                <td data-label="Status"><Tag tone={TONE[i.item_status]}>{i.item_status.replaceAll('_', ' ')}</Tag></td>
                <td className="actions">
                  {NEXT[i.item_status].map(([s, label]) => <Button key={s} variant="quiet" size="sm" onClick={() => move(i, s)}>{label}</Button>)}
                  {NEXT[i.item_status].length > 0 && <Button variant="quiet" size="sm" onClick={() => setDialog({ type: 'item', item: i })}>Edit</Button>}
                </td>
              </tr>
            ))}</tbody>
          </table>
        )}
      </Panel>
      <Panel title="Available study time" action={<Button variant="outline" size="sm" onClick={() => setDialog({ type: 'availability' })}>Edit</Button>}>
        {data.resting_hours != null && <p>Rest kept free: {data.resting_hours} hours a day.</p>}
        {(data.rest_warnings ?? []).map((w) => <Message key={w} tone="error">{w}</Message>)}
        {data.availability.length === 0 ? <p className="muted">No study time entered yet.</p> : <ul>{data.availability.map((a, i) => <li key={i}>{DAYS[a.day_of_week - 1]}, {a.start_time} to {a.end_time}</li>)}</ul>}
      </Panel>
      <Panel title="Suggested schedule" note="Built from your open tasks (earliest assessment first) and available time. It is a suggestion; you can change it.">
        {data.schedule.length === 0 ? <p className="muted">Nothing to schedule yet. Add tasks and enter your available time.</p> : (
          Object.entries(days).map(([date, blocks]) => (
            <div key={date} className="schedule-day"><h3>{formatDate(date)}</h3>
              <ul>{blocks.map((b, i) => <li key={i}>{b.start.slice(0, 5)} to {b.end.slice(0, 5)}: {b.title}</li>)}</ul></div>
          ))
        )}
      </Panel>
      {dialog?.type === 'item' && <ItemForm item={dialog.item} preset={dialog.preset} courses={data.courses} onClose={() => setDialog(null)} onSaved={done} />}
      {dialog?.type === 'availability' && <AvailabilityForm slots={data.availability} resting={data.resting_hours} onClose={() => setDialog(null)} onSaved={done} />}
    </>
  )
}

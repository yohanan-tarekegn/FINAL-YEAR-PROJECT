import { useCallback, useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Field, LoadError, Loading, Message, PageHead, Pager, Panel } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { addOffering, assignLecturer, deleteOffering, getOfferings, unassignLecturer } from '../../services/department.js'

function Offerings({ period, onPeriod }) {
  const [page, setPage] = useState(1)
  const load = useCallback(() => getOfferings(period, page), [period, page])
  const { data, error, loading, reload } = useAsync(load)
  const [form, setForm] = useState({ course_code: '', section: 'A' })
  const [pick, setPick] = useState({})
  const [msg, setMsg] = useState(null)
  const [problem, setProblem] = useState(null)
  if (loading) return <Loading label="Loading offerings" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const guard = (fn, text) => async (...a) => { setProblem(null); try { await fn(...a); setMsg(text ?? null); await reload() } catch (e) { setProblem(e.message) } }
  const create = (e) => { e.preventDefault(); guard(() => addOffering({ ...form, period: data.period }), 'Offering created.')() }
  return (
    <>
      <Panel>
        <Field as="select" label="Semester" value={data.period ?? ''} onChange={(e) => { setPage(1); onPeriod(e.target.value) }}>
          {data.periods.map((p) => <option key={p.id} value={p.id}>{p.label} ({p.status})</option>)}
        </Field>
      </Panel>
      {!data.period ? <Panel><p className="muted">There is no semester yet. The registrar adds semesters under Academic Periods.</p></Panel> : (
        <>
          {msg && <Message tone="success">{msg}</Message>}
          {problem && <Message>{problem}</Message>}
          <Panel title="Create an offering" note="An offering is a course given in one semester, in a section.">
            <form onSubmit={create} className="form-row">
              <Field as="select" label="Course" required value={form.course_code} onChange={(e) => setForm((f) => ({ ...f, course_code: e.target.value }))}>
                <option value="">Choose…</option>{data.courses.map((c) => <option key={c.course_code} value={c.course_code}>{c.course_code} {c.title}</option>)}
              </Field>
              <Field label="Section" required maxLength={10} value={form.section} onChange={(e) => setForm((f) => ({ ...f, section: e.target.value }))} />
              <Button type="submit" icon={Plus}>Create</Button>
            </form>
          </Panel>
          <Panel title="Offerings and lecturers" note="A lecturer sees students only in the offerings assigned to them. Removing an assignment ends that access.">
            {data.offerings.length === 0 ? <p className="muted">No offerings in this semester yet.</p> : (
              <div className="table-scroll"><table className="table">
                <thead><tr><th>Course</th><th>Section</th><th>Lecturers</th><th>Assign</th><th><span className="sr-only">Actions</span></th></tr></thead>
                <tbody>{data.offerings.map((o) => (
                  <tr key={o.id}>
                    <td><strong>{o.course_code}</strong> {o.title}</td><td>{o.section}</td>
                    <td>{o.lecturers.length === 0 ? <span className="muted">None</span> : o.lecturers.map((l) => (
                      <div key={l.staff_id}>{l.name} <Button variant="quiet" size="sm" onClick={guard(() => unassignLecturer(o.id, l.staff_id), 'Assignment removed.')}>Remove</Button></div>
                    ))}</td>
                    <td><div className="form-row">
                      <select aria-label={`Lecturer for ${o.course_code} ${o.section}`} value={pick[o.id] ?? ''} onChange={(e) => setPick((p) => ({ ...p, [o.id]: e.target.value }))}>
                        <option value="">Choose lecturer…</option>{data.lecturers.map((l) => <option key={l.staff_id} value={l.staff_id}>{l.name}</option>)}
                      </select>
                      <Button size="sm" disabled={!pick[o.id]} onClick={guard(() => assignLecturer(o.id, pick[o.id]), 'Lecturer assigned.')}>Assign</Button>
                    </div></td>
                    <td>{!o.in_use && <Button variant="quiet" size="sm" onClick={guard(() => deleteOffering(o.id), 'Offering removed.')}>Remove offering</Button>}</td>
                  </tr>
                ))}</tbody>
              </table></div>
            )}
            <Pager paging={data.paging} onPage={setPage} />
          </Panel>
        </>
      )}
    </>
  )
}

export default function LecturerAssignmentPage() {
  const [period, setPeriod] = useState(null)
  return (
    <>
      <PageHead title="Lecturer Assignment" note="Create course offerings and assign lecturers of your department to them." />
      <Offerings period={period} onPeriod={setPeriod} />
    </>
  )
}

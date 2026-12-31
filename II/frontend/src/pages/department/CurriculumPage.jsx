import { useCallback, useState } from 'react'
import { Plus } from 'lucide-react'
import UploadPanel from '../../components/UploadPanel.jsx'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { API_BASE } from '../../config/env.js'
import { useAsync } from '../../hooks/useAsync.js'
import {
  addCurriculumCourse, addProgramme, createCurriculum, deleteCurriculum, getCurricula, getCurriculum, getCurriculumReadiness, getProgrammes,
  publishCurriculum, removeCurriculumCourse, retireCurriculum, uploadCurriculum,
} from '../../services/department.js'

const TONE = { draft: 'neutral', published: 'good', retired: 'neutral' }

function NewVersion({ programmes, versions, onClose, onSaved }) {
  const [form, setForm] = useState({ programme: programmes[0]?.id ?? '', version_label: '', effective_year: new Date().getFullYear(), copy_from: '' })
  const [error, setError] = useState(null)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    try { await onSaved(await createCurriculum({ ...form, effective_year: Number(form.effective_year), copy_from: form.copy_from || null })) } catch (err) { setError(err.message) }
  }
  return (
    <Dialog title="New curriculum version" onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        <Field as="select" label="Programme" name="programme" required value={form.programme} onChange={change}>
          {programmes.map((p) => <option key={p.id} value={p.id}>{p.name}</option>)}
        </Field>
        <Field label="Version name" name="version_label" required maxLength={40} value={form.version_label} onChange={change} />
        <Field label="Effective from (year)" name="effective_year" type="number" required value={form.effective_year} onChange={change} />
        <Field as="select" label="Start from an existing version (optional)" name="copy_from" value={form.copy_from} onChange={change}>
          <option value="">Empty draft</option>{versions.filter((v) => v.programme.id === form.programme).map((v) => <option key={v.id} value={v.id}>{v.version_label}</option>)}
        </Field>
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">Create draft</Button></div>
      </form>
    </Dialog>
  )
}

function AddCourse({ version, onSaved }) {
  const blank = { course_code: '', year_level: 1, semester: 1, is_required: 'true', title: '', credit_hours: '' }
  const [form, setForm] = useState(blank)
  const [error, setError] = useState(null)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    const body = { course_code: form.course_code, year_level: Number(form.year_level), semester: Number(form.semester), is_required: form.is_required === 'true' }
    if (form.title) { body.title = form.title; body.credit_hours = Number(form.credit_hours) }
    try { await addCurriculumCourse(version.id, body); setForm(blank); setError(null); await onSaved() } catch (err) { setError(err.message) }
  }
  return (
    <Panel title="Add a course" note="For a course that does not exist yet, also give its title and credit hours.">
      {error && <Message>{error}</Message>}
      <form onSubmit={submit} className="form-row">
        <Field label="Course code" name="course_code" required maxLength={20} value={form.course_code} onChange={change} />
        <Field label="Year" name="year_level" type="number" min="1" max="6" required value={form.year_level} onChange={change} />
        <Field label="Semester" name="semester" type="number" min="1" max="3" required value={form.semester} onChange={change} />
        <Field as="select" label="Type" name="is_required" value={form.is_required} onChange={change}><option value="true">Required</option><option value="false">Elective</option></Field>
        <Field label="Title (new course)" name="title" maxLength={150} value={form.title} onChange={change} />
        <Field label="Credit hours (new course)" name="credit_hours" type="number" min="1" max="30" value={form.credit_hours} onChange={change} />
        <Button type="submit" icon={Plus}>Add</Button>
      </form>
    </Panel>
  )
}

function Version({ id, onChanged, onGone }) {
  const load = useCallback(() => getCurriculum(id), [id])
  const { data: v, error, loading, reload } = useAsync(load)
  const ready = useAsync(useCallback(() => getCurriculumReadiness(id), [id]))
  const [msg, setMsg] = useState(null)
  const [problem, setProblem] = useState(null)
  if (loading) return <Loading label="Loading curriculum" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const refresh = async (text) => { setProblem(null); if (text) setMsg(text); await reload(); await ready.reload(); await onChanged() }
  const act = (fn, text) => async () => { try { await fn(); await refresh(text) } catch (e) { setProblem(e.message) } }
  const draft = v.status === 'draft'
  const grouped = v.courses.reduce((acc, c) => { (acc[`Year ${c.year_level}, semester ${c.semester}`] ||= []).push(c); return acc }, {})
  return (
    <>
      <Panel title={`${v.programme.name}: ${v.version_label}`} note={`Effective from ${v.effective_year}. ${v.courses.length} course(s), ${v.total_credits} credit hours.`}
        action={<Tag tone={TONE[v.status]}>{v.status}</Tag>}>
        {msg && <Message tone="success">{msg}</Message>}
        {problem && <Message>{problem}</Message>}
        {draft && ready.data && (<>
          {ready.data.blocking.map((b) => <Message key={b}>{b}</Message>)}
          {ready.data.warnings.map((w) => <Message key={w} tone="info">{w}</Message>)}
          <div className="form-row">
            <Button disabled={!ready.data.can_publish} onClick={act(() => publishCurriculum(id), 'Published. Students on this version can see it.')}>Publish</Button>
            <Button variant="outline" onClick={act(async () => { await deleteCurriculum(id); onGone() })}>Delete draft</Button>
          </div>
        </>)}
        {v.status === 'published' && <Button variant="outline" onClick={act(() => retireCurriculum(id), 'Retired.')}>Retire this version</Button>}
        {Object.keys(grouped).length === 0 && <p className="muted">No courses yet.</p>}
        {Object.entries(grouped).map(([h, rows]) => (
          <div key={h} className="table-scroll"><table className="table table--compact">
            <caption className="sub">{h}</caption>
            <thead><tr><th>Code</th><th>Title</th><th className="num">Credits</th><th>Type</th><th>Prerequisites</th>{draft && <th><span className="sr-only">Actions</span></th>}</tr></thead>
            <tbody>{rows.map((c) => (
              <tr key={c.course_id}><td><strong>{c.course_code}</strong></td><td>{c.title}</td><td className="num">{c.credit_hours}</td><td>{c.is_required ? 'Required' : 'Elective'}</td>
                <td>{c.prerequisites.join(', ') || '-'}</td>
                {draft && <td><Button variant="quiet" size="sm" onClick={act(() => removeCurriculumCourse(id, c.course_id))}>Remove</Button></td>}</tr>
            ))}</tbody>
          </table></div>
        ))}
      </Panel>
      {draft && <AddCourse version={v} onSaved={() => refresh('Course added.')} />}
      {draft && (
        <UploadPanel title="Upload the whole curriculum" note="A CSV file replaces the courses of this draft and publishes it. A file with any error changes nothing."
          templateHref={`${API_BASE}/department/curriculum-template/`} send={(file, mode) => uploadCurriculum(id, file, mode)} confirmLabel="Load and publish"
          columns={[['course_code', 'Code'], ['title', 'Title'], ['credit_hours', 'Credits'], ['year_level', 'Year'], ['semester', 'Semester'], ['is_required', 'Required'], ['prerequisites', 'Prerequisites']]}
          onDone={() => refresh('The curriculum was loaded and published.')} />
      )}
    </>
  )
}

export default function CurriculumPage() {
  const list = useAsync(getCurricula)
  const prog = useAsync(getProgrammes)
  const [open, setOpen] = useState(null)
  const [dialog, setDialog] = useState(false)
  const [name, setName] = useState('')
  const [problem, setProblem] = useState(null)
  if (list.loading || prog.loading) return <Loading label="Loading curricula" />
  if (list.error || prog.error) return <LoadError error={list.error ?? prog.error} onRetry={() => { list.reload(); prog.reload() }} />
  const programmes = prog.data.programmes
  const addProg = async (e) => { e.preventDefault(); try { await addProgramme(name); setName(''); setProblem(null); await prog.reload() } catch (err) { setProblem(err.message) } }
  const selected = list.data.versions.find((v) => v.id === open)
  return (
    <>
      <PageHead title="Curriculum" note={`Curriculum versions of ${prog.data.department.name}. Students see a version only after you publish it.`}
        action={programmes.length > 0 && <Button icon={Plus} onClick={() => setDialog(true)}>New version</Button>} />
      <Panel title="Programmes" note="A programme groups the curriculum versions of one degree.">
        {problem && <Message>{problem}</Message>}
        {programmes.length > 0 ? <p>{programmes.map((p) => p.name).join(', ')}</p> : <p className="muted">No programme yet. Add the programme before creating a curriculum.</p>}
        <form onSubmit={addProg} className="form-row"><Field label="Add programme" value={name} maxLength={150} required onChange={(e) => setName(e.target.value)} /><Button type="submit" variant="outline">Add</Button></form>
      </Panel>
      <Panel title="Versions">
        {list.data.versions.length === 0 ? <p className="muted">No curriculum version yet.</p> : (
          <div className="table-scroll"><table className="table">
            <thead><tr><th>Programme</th><th>Version</th><th>Effective</th><th>Status</th><th><span className="sr-only">Open</span></th></tr></thead>
            <tbody>{list.data.versions.map((v) => (
              <tr key={v.id}><td>{v.programme.name}</td><td><strong>{v.version_label}</strong></td><td>{v.effective_year}</td><td><Tag tone={TONE[v.status]}>{v.status}</Tag></td>
                <td><Button variant="quiet" size="sm" onClick={() => setOpen(v.id)}>Open</Button></td></tr>
            ))}</tbody>
          </table></div>
        )}
      </Panel>
      {selected && <Version key={selected.id} id={selected.id} onChanged={list.reload} onGone={() => { setOpen(null); list.reload() }} />}
      {dialog && <NewVersion programmes={programmes} versions={list.data.versions} onClose={() => setDialog(false)}
        onSaved={async (v) => { setDialog(false); await list.reload(); setOpen(v.id) }} />}
    </>
  )
}

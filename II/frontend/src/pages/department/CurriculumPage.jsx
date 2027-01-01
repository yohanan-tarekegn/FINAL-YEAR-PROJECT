import { useCallback, useState } from 'react'
import { Plus } from 'lucide-react'
import UploadPanel from '../../components/UploadPanel.jsx'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { API_BASE, USE_MOCK } from '../../config/env.js'
import { curriculumPreview } from '../../mocks/curriculum.js'
import { useAsync } from '../../hooks/useAsync.js'
import {
  addCurriculumCourse, addProgramme, createCurriculum, deleteCurriculum, editCurriculumCourse, getCurricula, getCurriculum, getCurriculumReadiness, getProgrammes,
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
  const blank = { course_code: '', year_level: 1, semester: 1, is_required: 'true', difficulty_label: '', title: '', credit_hours: '' }
  const [form, setForm] = useState(blank)
  const [error, setError] = useState(null)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    const body = { course_code: form.course_code, year_level: Number(form.year_level), semester: Number(form.semester), is_required: form.is_required === 'true', difficulty_label: form.difficulty_label }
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
        <Field as="select" label="Difficulty" name="difficulty_label" value={form.difficulty_label} onChange={change}><option value="">Not set</option><option value="easy">Easy</option><option value="medium">Medium</option><option value="hard">Hard</option></Field>
        <Field label="Title (new course)" name="title" maxLength={150} value={form.title} onChange={change} />
        <Field label="Credit hours (new course)" name="credit_hours" type="number" min="1" max="30" value={form.credit_hours} onChange={change} />
        <Button type="submit" icon={Plus}>Add</Button>
      </form>
    </Panel>
  )
}

const ROMAN = { 1: 'I', 2: 'II', 3: 'III' }
const DIFFICULTY = { easy: ['Easy', 1], medium: ['Medium', 2], hard: ['Hard', 3] }

// The label is the department's judgment and comes from the course record; until one is set the table says so.
function Difficulty({ value }) {
  const d = DIFFICULTY[value]
  if (!d) return <span className="muted">Not set</span>
  return <span className="difficulty"><span aria-hidden="true" className="difficulty__dots">{'●'.repeat(d[1])}{'○'.repeat(3 - d[1])}</span> {d[0]}</span>
}

// The page as in Figure 4.13: the facts of one curriculum version and its courses, one table for each semester.
function Summary({ department, version: v, actions, onLabel, children }) {
  const courses = v.courses
  const rules = v.prerequisite_count ?? courses.reduce((n, c) => n + c.prerequisites.length, 0)
  const grouped = courses.reduce((acc, c) => { (acc[`Year ${c.year_level}, Semester ${ROMAN[c.semester] ?? c.semester}`] ||= []).push(c); return acc }, {})
  return (
    <>
      <PageHead title="Curriculum" action={actions} />
      <dl className="facts facts--tight">
        <div><dt>Programme</dt><dd>{v.programme.name}</dd></div>
        <div><dt>Version</dt><dd>{v.version_label}</dd></div>
        <div><dt>Status</dt><dd><Tag tone={TONE[v.status]}>{v.status.charAt(0).toUpperCase() + v.status.slice(1)}</Tag></dd></div>
        <div><dt>Courses</dt><dd>{v.course_count ?? courses.length}</dd></div>
        <div><dt>Prerequisite rules</dt><dd>{rules}</dd></div>
      </dl>
      {children}
      {Object.keys(grouped).length === 0 && <Panel><p className="muted">No courses yet. Use Upload courses to add them.</p></Panel>}
      {Object.entries(grouped).map(([h, rows]) => (
        <Panel key={h} title={h} className="curriculum-table">
          <div className="table-scroll"><table className="table">
            <thead><tr><th>Course</th><th className="num">Credits</th><th>Difficulty</th><th>Prerequisites</th></tr></thead>
            <tbody>{rows.map((c) => (
              <tr key={c.course_id}>
                <td><strong>{c.title}</strong> <span className="sub" style={{ display: 'inline', marginLeft: 6 }}>({c.course_code})</span></td>
                <td className="num">{c.credit_hours}</td>
                <td>{onLabel ? (
                  <select aria-label={`Difficulty of ${c.title}`} value={c.difficulty_label ?? ''} onChange={(e) => onLabel(c, e.target.value)}>
                    <option value="">Not set</option><option value="easy">Easy</option><option value="medium">Medium</option><option value="hard">Hard</option>
                  </select>
                ) : <Difficulty value={c.difficulty_label} />}</td>
                <td>{c.prerequisites.join(', ') || 'None'}</td>
              </tr>
            ))}</tbody>
          </table></div>
        </Panel>
      ))}
    </>
  )
}

function Preview() {
  const [note, setNote] = useState(false)
  const show = () => setNote(true)
  return (
    <Summary department={curriculumPreview.department.name} version={curriculumPreview}
      actions={<div className="btn-row"><Button variant="outline" onClick={show}>Upload courses</Button><Button onClick={show}>Check and publish</Button></div>}>
      {note && <Message tone="info">This is a preview with sample data. Connect the backend to upload or publish a curriculum.</Message>}
    </Summary>
  )
}

function Version({ id, department, onChanged, onGone }) {
  const load = useCallback(() => getCurriculum(id), [id])
  const { data: v, error, loading, reload } = useAsync(load)
  const ready = useAsync(useCallback(() => getCurriculumReadiness(id), [id]))
  const [msg, setMsg] = useState(null)
  const [problem, setProblem] = useState(null)
  const [panel, setPanel] = useState(null)
  if (loading) return <Loading label="Loading curriculum" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const refresh = async (text) => { setProblem(null); if (text) setMsg(text); await reload(); await ready.reload(); await onChanged() }
  const act = (fn, text) => async () => { try { await fn(); setPanel(null); await refresh(text) } catch (e) { setProblem(e.message) } }
  const draft = v.status === 'draft'
  const actions = draft && (
    <div className="btn-row">
      <Button variant="outline" onClick={() => setPanel(panel === 'upload' ? null : 'upload')}>Upload courses</Button>
      <Button onClick={() => setPanel(panel === 'check' ? null : 'check')}>Check and publish</Button>
    </div>
  )
  return (
    <>
      <Summary department={department} version={v} actions={actions}
        onLabel={draft ? async (c, value) => { try { await editCurriculumCourse(id, c.course_id, { difficulty_label: value }); await refresh() } catch (e) { setProblem(e.message) } } : null}>
        {msg && <Message tone="success">{msg}</Message>}
        {problem && <Message>{problem}</Message>}
        {panel === 'check' && ready.data && (
          <Panel title="Check before publishing" note="Students see this version only after it is published.">
            {ready.data.blocking.map((b) => <Message key={b}>{b}</Message>)}
            {ready.data.warnings.map((w) => <Message key={w} tone="info">{w}</Message>)}
            {ready.data.blocking.length === 0 && ready.data.warnings.length === 0 && <p>No problems found.</p>}
            <div className="form-row">
              <Button disabled={!ready.data.can_publish} onClick={act(() => publishCurriculum(id), 'Published. Students on this version can see it.')}>Publish</Button>
              <Button variant="outline" onClick={act(async () => { await deleteCurriculum(id); onGone() })}>Delete draft</Button>
            </div>
          </Panel>
        )}
        {panel === 'upload' && (
          <UploadPanel title="Upload courses" note="A CSV file replaces the courses of this draft and publishes it. A file with any error changes nothing."
            templateHref={`${API_BASE}/department/curriculum-template/`} send={(file, mode) => uploadCurriculum(id, file, mode)} confirmLabel="Load and publish"
            columns={[['course_code', 'Code'], ['title', 'Title'], ['credit_hours', 'Credits'], ['year_level', 'Year'], ['semester', 'Semester'], ['is_required', 'Required'], ['difficulty_label', 'Difficulty'], ['prerequisites', 'Prerequisites']]}
            onDone={() => { setPanel(null); return refresh('The curriculum was loaded and published.') }} />
        )}
        {v.status === 'published' && <Panel><Button variant="outline" onClick={act(() => retireCurriculum(id), 'Retired.')}>Retire this version</Button></Panel>}
      </Summary>
      {draft && <AddCourse version={v} onSaved={() => refresh('Course added.')} />}
      {draft && v.courses.length > 0 && (
        <Panel title="Remove a course from this draft">
          <div className="table-scroll"><table className="table table--compact"><tbody>{v.courses.map((c) => (
            <tr key={c.course_id}><td><strong>{c.course_code}</strong> {c.title}</td><td><Button variant="quiet" size="sm" onClick={act(() => removeCurriculumCourse(id, c.course_id))}>Remove</Button></td></tr>
          ))}</tbody></table></div>
        </Panel>
      )}
    </>
  )
}

function Live() {
  const list = useAsync(getCurricula)
  const prog = useAsync(getProgrammes)
  const [open, setOpen] = useState(null)
  const [dialog, setDialog] = useState(false)
  const [name, setName] = useState('')
  const [problem, setProblem] = useState(null)
  if (list.loading || prog.loading) return <Loading label="Loading curricula" />
  if (list.error || prog.error) return <LoadError error={list.error ?? prog.error} onRetry={() => { list.reload(); prog.reload() }} />
  const programmes = prog.data.programmes
  const versions = list.data.versions
  const addProg = async (e) => { e.preventDefault(); try { await addProgramme(name); setName(''); setProblem(null); await prog.reload() } catch (err) { setProblem(err.message) } }
  const selected = versions.find((v) => v.id === open) ?? versions.find((v) => v.status === 'draft') ?? versions[0]
  return (
    <>
      {selected ? <Version key={selected.id} id={selected.id} department={prog.data.department.name} onChanged={list.reload} onGone={() => { setOpen(null); list.reload() }} />
        : <PageHead title="Curriculum" note={`Curriculum versions of ${prog.data.department.name}. Students see a version only after you publish it.`} />}
      <Panel title="Versions" action={programmes.length > 0 && <Button variant="outline" icon={Plus} onClick={() => setDialog(true)}>New version</Button>}>
        {versions.length === 0 ? <p className="muted">No curriculum version yet.</p> : (
          <div className="table-scroll"><table className="table">
            <thead><tr><th>Programme</th><th>Version</th><th>Effective</th><th>Status</th><th><span className="sr-only">Open</span></th></tr></thead>
            <tbody>{versions.map((v) => (
              <tr key={v.id}><td>{v.programme.name}</td><td><strong>{v.version_label}</strong></td><td>{v.effective_year}</td><td><Tag tone={TONE[v.status]}>{v.status}</Tag></td>
                <td><Button variant="quiet" size="sm" onClick={() => setOpen(v.id)}>Open</Button></td></tr>
            ))}</tbody>
          </table></div>
        )}
      </Panel>
      <Panel title="Programmes" note="A programme groups the curriculum versions of one degree.">
        {problem && <Message>{problem}</Message>}
        {programmes.length > 0 ? <p>{programmes.map((p) => p.name).join(', ')}</p> : <p className="muted">No programme yet. Add the programme before creating a curriculum.</p>}
        <form onSubmit={addProg} className="form-row"><Field label="Add programme" value={name} maxLength={150} required onChange={(e) => setName(e.target.value)} /><Button type="submit" variant="outline">Add</Button></form>
      </Panel>
      {dialog && <NewVersion programmes={programmes} versions={versions} onClose={() => setDialog(false)}
        onSaved={async (v) => { setDialog(false); await list.reload(); setOpen(v.id) }} />}
    </>
  )
}

export default function CurriculumPage() {
  return USE_MOCK ? <Preview /> : <Live />
}

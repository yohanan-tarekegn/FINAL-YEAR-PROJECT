import { useCallback, useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Pager, Panel, Tag } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { addCourse, editCourse, getCourses, setPrerequisites } from '../../services/department.js'

function CourseDialog({ course, onClose, onSaved }) {
  const [form, setForm] = useState({ course_code: course?.course_code ?? '', title: course?.title ?? '', credit_hours: course?.credit_hours ?? '' })
  const [error, setError] = useState(null)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    const body = { ...form, credit_hours: Number(form.credit_hours) }
    try { if (course) await editCourse(course.id, body); else await addCourse(body); await onSaved(course ? 'Course saved.' : 'Course added.') } catch (err) { setError(err.message) }
  }
  return (
    <Dialog title={course ? `Edit ${course.course_code}` : 'Add course'} onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        {!course && <Field label="Course code" name="course_code" required maxLength={20} value={form.course_code} onChange={change} />}
        <Field label="Title" name="title" required maxLength={150} value={form.title} onChange={change} />
        <Field label="Credit hours" name="credit_hours" type="number" min="1" max="30" required value={form.credit_hours} onChange={change} />
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">Save</Button></div>
      </form>
    </Dialog>
  )
}

function PrerequisiteDialog({ course, onClose, onSaved }) {
  const [text, setText] = useState(course.prerequisites.join(', '))
  const [error, setError] = useState(null)
  const submit = async (e) => {
    e.preventDefault()
    try { await setPrerequisites(course.id, text.split(/[,;\s]+/).filter(Boolean)); await onSaved('Prerequisites saved.') } catch (err) { setError(err.message) }
  }
  return (
    <Dialog title={`Prerequisites of ${course.course_code}`} onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        <Field label="Course codes, separated by commas" hint="A course cannot need itself, and courses cannot need each other in a circle." value={text} onChange={(e) => setText(e.target.value)} />
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">Save</Button></div>
      </form>
    </Dialog>
  )
}

export default function CoursesPage() {
  const [q, setQ] = useState('')
  const [term, setTerm] = useState('')
  const [page, setPage] = useState(1)
  const { data, error, loading, reload } = useAsync(useCallback(() => getCourses(term, page), [term, page]))
  const [dialog, setDialog] = useState(null)
  const [notice, setNotice] = useState(null)
  if (error) return <LoadError error={error} onRetry={reload} />
  const done = async (text) => { setDialog(null); await reload(); setNotice(text) }
  return (
    <>
      <PageHead title="Courses and Prerequisites" note="Courses of your curricula and the courses they depend on."
        action={<Button icon={Plus} onClick={() => setDialog({ type: 'course' })}>Add course</Button>} />
      {notice && <Message tone="success">{notice}</Message>}
      <Panel>
        <form className="form-row" onSubmit={(e) => { e.preventDefault(); setPage(1); setTerm(q) }}>
          <Field label="Search by code or title" value={q} onChange={(e) => setQ(e.target.value)} /><Button type="submit" variant="outline">Search</Button>
        </form>
        {loading ? <Loading label="Loading courses" /> : data.courses.length === 0 ? <p className="muted">No courses found.</p> : (
          <div className="table-scroll"><table className="table">
            <thead><tr><th>Code</th><th>Title</th><th className="num">Credits</th><th>Prerequisites</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>{data.courses.map((c) => (
              <tr key={c.id}><td><strong>{c.course_code}</strong></td><td>{c.title}</td><td className="num">{c.credit_hours}</td><td>{c.prerequisites.join(', ') || '-'}</td>
                <td>{c.can_edit
                  ? <><Button variant="quiet" size="sm" disabled={c.title_locked} onClick={() => setDialog({ type: 'course', course: c })}>Edit</Button>
                    <Button variant="quiet" size="sm" onClick={() => setDialog({ type: 'pre', course: c })}>Prerequisites</Button></>
                  : <Tag>Shared with another department</Tag>}</td></tr>
            ))}</tbody>
          </table></div>
        )}
        <Pager paging={data?.paging} onPage={setPage} />
      </Panel>
      {dialog?.type === 'course' && <CourseDialog course={dialog.course} onClose={() => setDialog(null)} onSaved={done} />}
      {dialog?.type === 'pre' && <PrerequisiteDialog course={dialog.course} onClose={() => setDialog(null)} onSaved={done} />}
    </>
  )
}

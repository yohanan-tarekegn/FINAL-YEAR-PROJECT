import { useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDateTime } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import * as api from '../../services/academicData.js'
import './student.css'

const STATUS = { planned: 'Planned', in_progress: 'In progress', completed: 'Completed', dropped: 'Dropped' }
const NEXT_LABEL = { in_progress: 'Start', completed: 'Complete', dropped: 'Drop' }
const CATEGORY = { illness: 'Illness', family: 'Family', financial: 'Financial', work: 'Work', housing: 'Housing', internet_power: 'Internet or power', other: 'Other' }
const LEVEL = { 0: '0 None', 1: '1 A little', 2: '2 A lot', 3: '3 Very serious' }
const toLocalInput = (iso) => (iso ? new Date(new Date(iso).getTime() - new Date(iso).getTimezoneOffset() * 60000).toISOString().slice(0, 16) : '')
const errorOf = (err) => err.details?.detail ?? Object.values(err.details ?? {}).flat()[0] ?? err.message

function Form({ title, onClose, onSubmit, children, submit = 'Save' }) {
  const [error, setError] = useState(null)
  const go = async (e) => { e.preventDefault(); try { await onSubmit() } catch (err) { setError(typeof errorOf(err) === 'string' ? errorOf(err) : err.message) } }
  return (
    <Dialog title={title} onClose={onClose}>
      <form onSubmit={go} className="dialog__form">
        {error && <Message>{error}</Message>}
        {children}
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">{submit}</Button></div>
      </form>
    </Dialog>
  )
}

function AddCourse({ data, onClose, onSaved }) {
  const [f, setF] = useState({ course_offering: '', course_status: 'in_progress', final_grade: '', grade_point: '' })
  const change = (e) => setF((x) => ({ ...x, [e.target.name]: e.target.value }))
  const done = f.course_status === 'completed'
  return (
    <Form title="Add a course" onClose={onClose} submit="Add" onSubmit={async () => {
      await api.addCourse({ course_offering: f.course_offering, course_status: f.course_status, ...(done ? { final_grade: f.final_grade, grade_point: f.grade_point } : {}) })
      await onSaved('Course added.')
    }}>
      <Field as="select" label="Course offering" name="course_offering" required value={f.course_offering} onChange={change} hint="Only courses of your programme's published curriculum are listed.">
        <option value="">Choose…</option>{data.offering_choices.map((o) => <option key={o.id} value={o.id}>{o.period_label}: {o.label}</option>)}
      </Field>
      <Field as="select" label="Status" name="course_status" value={f.course_status} onChange={change}>
        <option value="planned">Planned</option><option value="in_progress">In progress</option><option value="completed">Completed</option>
      </Field>
      {done && <>
        <Field label="Final grade" name="final_grade" required maxLength={3} placeholder="B+" value={f.final_grade} onChange={change} />
        <Field label="Grade point" name="grade_point" type="number" step="0.01" min="0" max="4" required value={f.grade_point} onChange={change} />
      </>}
    </Form>
  )
}

const HOURS = [['0-2', '0 to 2 hours'], ['3-5', '3 to 5 hours'], ['6-10', '6 to 10 hours'], ['over-10', 'More than 10 hours']]
const ATTENDANCE = [['below-50', 'Below 50%'], ['50-74', '50% to 74%'], ['75-89', '75% to 89%'], ['90-up', '90% and above']]

/** FR-12: ranges for weekly study hours and class attendance, and a correction of the counted attempt number (FR-20). */
function CourseHabits({ course, onClose, onSaved }) {
  const [f, setF] = useState({ study_hours_range: course.study_hours_range ?? '', attendance_range: course.attendance_range ?? '', attempt_number: course.attempt_number })
  const change = (e) => setF((x) => ({ ...x, [e.target.name]: e.target.value }))
  return (
    <Form title={`Study hours and attendance, ${course.course_code}`} onClose={onClose} onSubmit={async () => {
      await api.editCourse(course.id, { ...f, attempt_number: Number(f.attempt_number) }); await onSaved('Saved.')
    }}>
      <Field as="select" label="Weekly study hours for this course" name="study_hours_range" value={f.study_hours_range} onChange={change}>
        <option value="">Not selected</option>{HOURS.map(([v, l]) => <option key={v} value={v}>{l}</option>)}
      </Field>
      <Field as="select" label="Class attendance" name="attendance_range" value={f.attendance_range} onChange={change}>
        <option value="">Not selected</option>{ATTENDANCE.map(([v, l]) => <option key={v} value={v}>{l}</option>)}
      </Field>
      <Field label="Attempt number" name="attempt_number" type="number" min="1" max="20" required value={f.attempt_number} onChange={change}
        hint="Counted from the courses you entered. Correct it if it is wrong." />
    </Form>
  )
}

function CompleteCourse({ course, onClose, onSaved }) {
  const [f, setF] = useState({ final_grade: course.final_grade ?? '', grade_point: course.grade_point ?? '' })
  const change = (e) => setF((x) => ({ ...x, [e.target.name]: e.target.value }))
  return (
    <Form title={`Final grade, ${course.course_code}`} onClose={onClose} onSubmit={async () => {
      await api.editCourse(course.id, { course_status: 'completed', ...f }); await onSaved('Grade saved.')
    }}>
      <Field label="Final grade" name="final_grade" required maxLength={3} value={f.final_grade} onChange={change} />
      <Field label="Grade point" name="grade_point" type="number" step="0.01" min="0" max="4" required value={f.grade_point} onChange={change} />
    </Form>
  )
}

function MarkForm({ course, mark, types, onClose, onSaved }) {
  const [f, setF] = useState({ assessment_type: mark?.assessment_type ?? 'test', weight: mark?.weight ?? '', mark: mark?.mark ?? '', due_at: toLocalInput(mark?.due_at) })
  const change = (e) => setF((x) => ({ ...x, [e.target.name]: e.target.value }))
  return (
    <Form title={mark ? 'Edit assessment' : `Add an assessment, ${course.course_code}`} onClose={onClose} onSubmit={async () => {
      const body = { assessment_type: f.assessment_type, weight: f.weight, mark: f.mark === '' ? null : f.mark, due_at: f.due_at ? new Date(f.due_at).toISOString() : null }
      if (mark) await api.editMark(mark.id, body); else await api.addMark(course.id, body)
      await onSaved('Assessment saved.')
    }}>
      <Field as="select" label="Type" name="assessment_type" value={f.assessment_type} onChange={change}>{types.map((t) => <option key={t} value={t}>{t}</option>)}</Field>
      <Field label="Maximum marks (weight)" name="weight" type="number" step="0.01" min="0.01" max="100" required value={f.weight} onChange={change} hint="The weights of one course can add up to at most 100." />
      <Field label="Your mark (leave empty if not known yet)" name="mark" type="number" step="0.01" min="0" value={f.mark} onChange={change} />
      <Field label="Deadline or date (optional)" name="due_at" type="datetime-local" value={f.due_at} onChange={change} />
    </Form>
  )
}

function ResultForm({ periods, result, onClose, onSaved }) {
  const [f, setF] = useState({ academic_period: result?.period.id ?? '', semester_gpa: result?.semester_gpa ?? '', cgpa: result?.cgpa ?? '', credits_taken: result?.credits_taken ?? '' })
  const change = (e) => setF((x) => ({ ...x, [e.target.name]: e.target.value }))
  return (
    <Form title={result ? `Semester result, ${result.period.label}` : 'Add a semester result'} onClose={onClose} onSubmit={async () => {
      const body = { semester_gpa: f.semester_gpa, cgpa: f.cgpa === '' ? null : f.cgpa, credits_taken: Number(f.credits_taken) }
      if (result) await api.editResult(result.id, body); else await api.addResult({ ...body, academic_period: f.academic_period })
      await onSaved('Semester result saved.')
    }}>
      {!result && <Field as="select" label="Semester" name="academic_period" required value={f.academic_period} onChange={change}><option value="">Choose…</option>{periods.map((p) => <option key={p.id} value={p.id}>{p.label}</option>)}</Field>}
      <Field label="Semester GPA" name="semester_gpa" type="number" step="0.01" min="0" max="4" required value={f.semester_gpa} onChange={change} />
      <Field label="CGPA (optional)" name="cgpa" type="number" step="0.01" min="0" max="4" value={f.cgpa} onChange={change} />
      <Field label="Credit hours taken" name="credits_taken" type="number" min="0" max="60" required value={f.credits_taken} onChange={change} />
    </Form>
  )
}

function FactorForm({ periods, factor, onClose, onSaved }) {
  const [f, setF] = useState({ academic_period: factor?.period.id ?? '', categories: factor?.categories ?? [], impact_level: factor?.impact_level ?? 1, share_with_lecturer: factor?.share_with_lecturer ?? false })
  const change = (e) => setF((x) => ({ ...x, [e.target.name]: e.target.type === 'checkbox' ? e.target.checked : e.target.value }))
  const tick = (k) => setF((x) => ({ ...x, categories: x.categories.includes(k) ? x.categories.filter((c) => c !== k) : [...x.categories, k] }))
  return (
    <Form title={factor ? 'Edit external factors' : 'State an external factor'} onClose={onClose} onSubmit={async () => {
      if (factor) await api.editFactor(factor.id, { categories: f.categories, impact_level: Number(f.impact_level), share_with_lecturer: f.share_with_lecturer })
      else await api.addFactor({ ...f, impact_level: Number(f.impact_level) })
      await onSaved('Saved.')
    }}>
      <p className="muted">Optional. Tick what affects your study and give one level for all of it. Only the ticked categories and the level are stored. Do not write details anywhere: nothing else is asked or kept.</p>
      {!factor && <>
        <Field as="select" label="Semester" name="academic_period" required value={f.academic_period} onChange={change}><option value="">Choose…</option>{periods.map((p) => <option key={p.id} value={p.id}>{p.label}</option>)}</Field>
      </>}
      <fieldset className="checks"><legend>What affects your study</legend>{Object.entries(CATEGORY).map(([k, v]) => (
        <label key={k} className="check"><input type="checkbox" checked={f.categories.includes(k)} onChange={() => tick(k)} /> {v}</label>))}</fieldset>
      <Field as="select" label="Overall effect on your study" name="impact_level" value={f.impact_level} onChange={change}>{Object.entries(LEVEL).map(([k, v]) => <option key={k} value={k}>{v}</option>)}</Field>
      <label className="check"><input type="checkbox" name="share_with_lecturer" checked={f.share_with_lecturer} onChange={change} /> Share this with the lecturers of my courses. If not shared, they see only that a private reason exists.</label>
    </Form>
  )
}

export default function AcademicDataPage() {
  const { data, error, loading, reload } = useAsync(api.getAcademicData)
  const [dialog, setDialog] = useState(null)
  const [notice, setNotice] = useState(null)
  const [problem, setProblem] = useState(null)
  const [pick, setPick] = useState('')
  if (loading) return <Loading label="Loading your academic data" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const done = async (text) => { setDialog(null); setProblem(null); await reload(); setNotice(text) }
  const act = (fn, text) => async () => { setProblem(null); try { await fn(); await done(text) } catch (e) { setProblem(errorOf(e)) } }
  const asString = (x) => (typeof x === 'string' ? x : 'The request could not be completed.')

  return (
    <>
      <PageHead title="My Academic Data" note="The courses, marks, grades and external factors that you enter. Everything here is student-reported and can be corrected or deleted by you." />
      {notice && <Message tone="success">{notice}</Message>}
      {problem && <Message>{asString(problem)}</Message>}

      <Panel title="Who can see what" note="You accepted this when you registered.">
        <ul>{data.notice.items.map((i) => <li key={i}>{i}</li>)}</ul>
      </Panel>

      <Panel title="Programme" note="Your courses are chosen from the published curriculum of your programme.">
        {data.programme ? <p><strong>{data.programme.name}</strong>, {data.programme.department} ({data.programme.version_label})</p> : <p className="muted">Not chosen yet.</p>}
        {data.programme_options.length === 0 ? <p className="muted">No programme has a published curriculum for your admission year yet.</p> : (
          <div className="form-row">
            <Field as="select" label={data.programme ? 'Change programme' : 'Choose your programme'} value={pick} onChange={(e) => setPick(e.target.value)}>
              <option value="">Choose…</option>{data.programme_options.map((o) => <option key={o.programme_id} value={o.programme_id}>{o.name} ({o.department})</option>)}
            </Field>
            <Button variant="outline" disabled={!pick} onClick={act(() => api.chooseProgramme(pick), 'Programme saved.')}>Save</Button>
          </div>
        )}
      </Panel>

      <Panel title="Courses and assessments" action={<Button icon={Plus} disabled={!data.programme} onClick={() => setDialog({ type: 'course' })}>Add course</Button>}>
        {data.courses.length === 0 ? <p className="muted">No courses entered yet.</p> : data.courses.map((c) => (
          <section key={c.id} className="entry">
            <header>
              <div><strong>{c.title}</strong> <span className="sub">{c.course_code}, {c.period.label}, attempt {c.attempt_number}</span>
                {(c.study_hours_range || c.attendance_range) && <span className="sub">Study {c.study_hours_range ? HOURS.find(([v]) => v === c.study_hours_range)?.[1] : 'not selected'} a week, attendance {c.attendance_range ? ATTENDANCE.find(([v]) => v === c.attendance_range)?.[1] : 'not selected'}</span>}</div>
              <div><Tag tone={c.course_status === 'completed' ? 'good' : 'neutral'}>{STATUS[c.course_status]}</Tag> <Tag>Student-reported</Tag></div>
            </header>
            {c.final_grade && <p>Final grade <strong>{c.final_grade}</strong>, grade point {c.grade_point}</p>}
            {c.marks.length > 0 && (
              <table className="table table--compact"><thead><tr><th>Type</th><th className="num">Out of</th><th className="num">Your mark</th><th>Date</th><th><span className="sr-only">Actions</span></th></tr></thead>
                <tbody>{c.marks.map((m) => (
                  <tr key={m.id}><td>{m.assessment_type}</td><td className="num">{m.weight}</td><td className="num">{m.mark ?? <span className="muted">not yet</span>}</td><td>{m.due_at ? formatDateTime(m.due_at) : '-'}</td>
                    <td><Button variant="quiet" size="sm" onClick={() => setDialog({ type: 'mark', course: c, mark: m })}>Edit</Button><Button variant="quiet" size="sm" onClick={act(() => api.deleteMark(m.id), 'Assessment deleted.')}>Delete</Button></td></tr>
                ))}</tbody></table>
            )}
            <div className="entry__actions">
              {c.course_status !== 'dropped' && <Button variant="outline" size="sm" onClick={() => setDialog({ type: 'mark', course: c })}>Add assessment</Button>}
              {c.course_status !== 'dropped' && <Button variant="outline" size="sm" onClick={() => setDialog({ type: 'habits', course: c })}>Study hours and attendance</Button>}
              {c.next_statuses.map((s) => s === 'completed'
                ? <Button key={s} variant="outline" size="sm" onClick={() => setDialog({ type: 'complete', course: c })}>{NEXT_LABEL[s]}</Button>
                : <Button key={s} variant="outline" size="sm" onClick={act(() => api.editCourse(c.id, { course_status: s }), 'Course updated.')}>{NEXT_LABEL[s]}</Button>)}
              {c.course_status === 'completed' && <Button variant="outline" size="sm" onClick={() => setDialog({ type: 'complete', course: c })}>Correct grade</Button>}
              <Button variant="quiet" size="sm" onClick={act(() => api.deleteCourse(c.id), 'Course deleted.')}>Delete course</Button>
            </div>
          </section>
        ))}
      </Panel>

      <Panel title="Semester results" action={<Button icon={Plus} onClick={() => setDialog({ type: 'result' })}>Add result</Button>} note="Semester GPA and CGPA as you know them.">
        {data.semester_results.length === 0 ? <p className="muted">No semester results entered yet.</p> : (
          <table className="table"><thead><tr><th>Semester</th><th className="num">GPA</th><th className="num">CGPA</th><th className="num">Credits</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>{data.semester_results.map((r) => (
              <tr key={r.id}><td>{r.period.label}</td><td className="num">{r.semester_gpa}</td><td className="num">{r.cgpa ?? '-'}</td><td className="num">{r.credits_taken}</td>
                <td><Button variant="quiet" size="sm" onClick={() => setDialog({ type: 'result', result: r })}>Edit</Button><Button variant="quiet" size="sm" onClick={act(() => api.deleteResult(r.id), 'Result deleted.')}>Delete</Button></td></tr>
            ))}</tbody></table>
        )}
      </Panel>

      <Panel title="External factors (optional)" action={<Button icon={Plus} onClick={() => setDialog({ type: 'factor' })}>Add</Button>}
        note="Things outside your studies that affect them: ticked categories and one level. Lecturers do not see these unless you share them.">
        {data.external_factors.length === 0 ? <p className="muted">None stated.</p> : (
          <table className="table"><thead><tr><th>Semester</th><th>Affects</th><th>Effect</th><th>Shared with lecturers</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>{data.external_factors.map((x) => (
              <tr key={x.id}><td>{x.period.label}</td><td>{x.categories.length ? x.categories.map((c) => CATEGORY[c]).join(', ') : 'Nothing ticked'}</td><td>{LEVEL[x.impact_level]}</td><td>{x.share_with_lecturer ? 'Yes' : 'No, private'}</td>
                <td><Button variant="quiet" size="sm" onClick={() => setDialog({ type: 'factor', factor: x })}>Edit</Button><Button variant="quiet" size="sm" onClick={act(() => api.deleteFactor(x.id), 'Deleted.')}>Delete</Button></td></tr>
            ))}</tbody></table>
        )}
      </Panel>

      {dialog?.type === 'course' && <AddCourse data={data} onClose={() => setDialog(null)} onSaved={done} />}
      {dialog?.type === 'habits' && <CourseHabits course={dialog.course} onClose={() => setDialog(null)} onSaved={done} />}
      {dialog?.type === 'complete' && <CompleteCourse course={dialog.course} onClose={() => setDialog(null)} onSaved={done} />}
      {dialog?.type === 'mark' && <MarkForm course={dialog.course} mark={dialog.mark} types={data.assessment_types} onClose={() => setDialog(null)} onSaved={done} />}
      {dialog?.type === 'result' && <ResultForm periods={data.periods} result={dialog.result} onClose={() => setDialog(null)} onSaved={done} />}
      {dialog?.type === 'factor' && <FactorForm periods={data.periods} factor={dialog.factor} onClose={() => setDialog(null)} onSaved={done} />}
    </>
  )
}

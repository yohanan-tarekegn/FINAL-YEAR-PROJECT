import { useCallback, useState } from 'react'
import { Plus } from 'lucide-react'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel } from '../../components/ui.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { addAssessment, deleteAssessment, getLecturerCourse, getScores, saveScores, updateAssessment } from '../../services/lecturer.js'
import OfferingPicker from './OfferingPicker.jsx'
import './lecturer.css'

function AssessmentForm({ offeringId, assessment, onClose, onSaved }) {
  const [form, setForm] = useState({ title: assessment?.title ?? '', assessment_type: assessment?.assessment_type ?? '', weight: assessment?.weight ?? '', due_date: assessment?.due_date ?? '' })
  const [error, setError] = useState(null)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const submit = async (e) => {
    e.preventDefault()
    try {
      const body = { ...form, due_date: form.due_date || null }
      if (assessment) await updateAssessment(assessment.assessment_id, body); else await addAssessment(offeringId, body)
      await onSaved(assessment ? 'Assessment updated.' : 'Assessment added.')
    } catch (err) { setError(err.message) }
  }
  return (
    <Dialog title={assessment ? 'Edit assessment' : 'Add assessment'} onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {error && <Message>{error}</Message>}
        <Field label="Title" name="title" required value={form.title} onChange={change} />
        <Field label="Type (for example quiz, test, project)" name="assessment_type" required value={form.assessment_type} onChange={change} />
        <Field label="Weight (points toward the course total)" name="weight" type="number" step="0.01" min="0.01" required value={form.weight} onChange={change} />
        <Field label="Due date (optional)" name="due_date" type="date" value={form.due_date ?? ''} onChange={change} />
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit">Save</Button></div>
      </form>
    </Dialog>
  )
}

function ScoreSheet({ assessment, students, onClose, onSaved }) {
  const { data, error, loading } = useAsync(useCallback(() => getScores(assessment.assessment_id), [assessment.assessment_id]))
  const [values, setValues] = useState({})
  const [problem, setProblem] = useState(null)
  if (loading) return <Dialog title="Scores" onClose={onClose}><Loading /></Dialog>
  if (error) return <Dialog title="Scores" onClose={onClose}><Message>{error.message}</Message></Dialog>
  const current = (id) => values[id] ?? (data.scores[id] ?? '')
  const submit = async (e) => {
    e.preventDefault()
    const scores = students.filter((s) => current(s.registration_id) !== '').map((s) => ({ registration_id: s.registration_id, score: current(s.registration_id) }))
    if (scores.length === 0) { setProblem('Enter at least one score.'); return }
    try { const res = await saveScores(assessment.assessment_id, scores); await onSaved(`${res.saved} score${res.saved === 1 ? '' : 's'} saved.`) } catch (err) { setProblem(err.message) }
  }
  return (
    <Dialog title={`Scores: ${assessment.title} (out of ${assessment.weight})`} onClose={onClose}>
      <form onSubmit={submit} className="dialog__form">
        {problem && <Message>{problem}</Message>}
        {!data.can_edit && <Message tone="info">This period is closed, so scores can no longer change.</Message>}
        <table className="table">
          <thead><tr><th>Student</th><th>Score</th></tr></thead>
          <tbody>{students.map((s) => (
            <tr key={s.registration_id}><td>{s.student_number}, {s.full_name}</td>
              <td><input className="score-input" type="number" step="0.01" min="0" max={assessment.weight} aria-label={`Score for ${s.full_name}`} disabled={!data.can_edit}
                value={current(s.registration_id)} onChange={(e) => setValues((v) => ({ ...v, [s.registration_id]: e.target.value }))} /></td></tr>
          ))}</tbody>
        </table>
        <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Close</Button>{data.can_edit && <Button type="submit">Save scores</Button>}</div>
      </form>
    </Dialog>
  )
}

function Assessments({ id }) {
  const { data, error, loading, reload } = useAsync(useCallback(() => getLecturerCourse(id), [id]))
  const [form, setForm] = useState(null)
  const [scoring, setScoring] = useState(null)
  const [notice, setNotice] = useState(null)
  const [problem, setProblem] = useState(null)
  if (loading) return <Loading label="Loading assessments" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const done = async (text) => { setForm(null); setScoring(null); await reload(); setNotice(text) }
  const remove = async (a) => { setProblem(null); try { await deleteAssessment(a.assessment_id); await done('Assessment deleted.') } catch (e) { setProblem(e.message) } }
  return (
    <Panel title={`${data.course_code}, ${data.course_title}`} note={`Total weight ${data.total_weight}`}
      action={data.can_edit && <Button icon={Plus} onClick={() => setForm({})}>Add assessment</Button>}>
      {notice && <Message tone="success">{notice}</Message>}
      {problem && <Message>{problem}</Message>}
      {!data.can_edit && <Message tone="info">This period is closed, so assessment information is read-only.</Message>}
      {data.assessments.length === 0 ? <p className="muted">No assessments yet.</p> : (
        <table className="table table--stack">
          <thead><tr><th>Assessment</th><th>Type</th><th>Weight</th><th>Due</th><th>Scores</th><th><span className="sr-only">Actions</span></th></tr></thead>
          <tbody>{data.assessments.map((a) => (
            <tr key={a.assessment_id}>
              <td data-label="Assessment">{a.title}</td><td data-label="Type">{a.assessment_type}</td><td data-label="Weight">{a.weight}</td>
              <td data-label="Due">{a.due_date ? formatDate(a.due_date) : <span className="muted">None</span>}</td>
              <td data-label="Scores">{a.recorded} of {data.students.length}</td>
              <td className="actions">
                <Button variant="quiet" size="sm" onClick={() => setScoring(a)}>Scores</Button>
                {data.can_edit && <Button variant="quiet" size="sm" onClick={() => setForm(a)}>Edit</Button>}
                {data.can_edit && <Button variant="quiet" size="sm" onClick={() => remove(a)}>Delete</Button>}
              </td>
            </tr>
          ))}</tbody>
        </table>
      )}
      {form && <AssessmentForm offeringId={id} assessment={form.assessment_id ? form : null} onClose={() => setForm(null)} onSaved={done} />}
      {scoring && <ScoreSheet assessment={scoring} students={data.students} onClose={() => setScoring(null)} onSaved={done} />}
    </Panel>
  )
}

export default function AssessmentsPage() {
  return (
    <>
      <PageHead title="Assessment Information" note="Assessments, weights, and scores for your courses." />
      <OfferingPicker>{(id) => <Assessments key={id} id={id} />}</OfferingPicker>
    </>
  )
}

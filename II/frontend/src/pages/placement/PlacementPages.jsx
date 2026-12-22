import { useCallback, useState } from 'react'
import { Button, Dialog, Field, LoadError, Loading, Message, PageHead, Panel, Tag } from '../../components/ui.jsx'
import { formatDateTime } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { deletePlacement, getPlacementEvaluation, getStudentChoices, listPlacement, savePlacement } from '../../services/placement.js'
import ResourceManager, { opt } from '../admin/ResourceManager.jsx'
import '../admin/admin.css'

const api = { list: listPlacement, save: savePlacement, remove: deletePlacement }
const STAGES = [['stage_one', 'Stage One'], ['stage_two', 'Stage Two']]
const stageName = (s) => STAGES.find(([v]) => v === s)?.[1] ?? s
const TONE = { open: 'good', draft: 'neutral', closed: 'neutral', verified: 'good', unverified: 'warning' }
const cycleOptions = (l) => opt(l.cycles, 'placement_cycle_id', (c) => `${c.cycle_name} (${c.academic_year})`)

const RESOURCES = {
  cycles: { key: 'cycles', label: 'Placement cycles', idKey: 'placement_cycle_id', noun: 'cycle',
    columns: [['cycle_name', 'Cycle'], ['academic_year', 'Year'], ['status', 'Status', (v) => <Tag tone={TONE[v]}>{v}</Tag>], ['stage_one_start', 'Stage One opens'], ['stage_one_end', 'Stage One closes'], ['stage_two_start', 'Stage Two opens'], ['stage_two_end', 'Stage Two closes']],
    fields: [{ name: 'cycle_name', label: 'Cycle name', required: true }, { name: 'academic_year', label: 'Academic year (for example 2026/27)', required: true },
      { name: 'status', label: 'Status', type: 'select', required: true, fixed: [['draft', 'Draft'], ['open', 'Open'], ['closed', 'Closed']], initial: 'draft' },
      { name: 'stage_one_start', label: 'Stage One opens', type: 'date' }, { name: 'stage_one_end', label: 'Stage One closes', type: 'date' },
      { name: 'stage_two_start', label: 'Stage Two opens', type: 'date' }, { name: 'stage_two_end', label: 'Stage Two closes', type: 'date' }] },
  fields: { key: 'fields', label: 'Academic fields', idKey: 'field_id', noun: 'field',
    filter: { param: 'placement_cycle', lookup: 'cycles', id: 'placement_cycle_id', label: (c) => `${c.cycle_name} (${c.academic_year})` },
    columns: [['cycle_name', 'Cycle'], ['field_code', 'Code'], ['field_name', 'Field'], ['is_pre_engineering', 'Pre-Engineering', (v) => (v ? 'Yes' : 'No')], ['is_active', 'Offered', (v) => <Tag tone={v ? 'good' : 'neutral'}>{v ? 'Yes' : 'No'}</Tag>]],
    fields: [{ name: 'placement_cycle', label: 'Cycle', type: 'select', required: true, options: cycleOptions }, { name: 'field_code', label: 'Code', required: true },
      { name: 'field_name', label: 'Field name', required: true }, { name: 'description', label: 'Description and approved requirements', as: 'textarea' },
      { name: 'is_pre_engineering', label: 'This is the Pre-Engineering field', type: 'checkbox', initial: false }, { name: 'is_active', label: 'Offered in this cycle', type: 'checkbox', initial: true }] },
  options: { key: 'engineering-options', label: 'Engineering programme options', idKey: 'engineering_option_id', noun: 'engineering option',
    filter: { param: 'placement_cycle', lookup: 'cycles', id: 'placement_cycle_id', label: (c) => `${c.cycle_name} (${c.academic_year})` },
    columns: [['cycle_name', 'Cycle'], ['programme_code', 'Code'], ['programme_name', 'Programme'], ['is_active', 'Offered', (v) => <Tag tone={v ? 'good' : 'neutral'}>{v ? 'Yes' : 'No'}</Tag>]],
    fields: [{ name: 'placement_cycle', label: 'Cycle', type: 'select', required: true, options: cycleOptions }, { name: 'programme_code', label: 'Code', required: true },
      { name: 'programme_name', label: 'Programme name', required: true }, { name: 'description', label: 'Description and approved requirements', as: 'textarea' },
      { name: 'is_active', label: 'Offered in this cycle', type: 'checkbox', initial: true }] },
  policies: { key: 'policies', label: 'Eligibility policies', idKey: 'eligibility_policy_id', noun: 'policy',
    columns: [['policy_name', 'Policy'], ['stage', 'Stage', stageName], ['approval_reference', 'Approval reference']],
    fields: [{ name: 'policy_name', label: 'Policy name', required: true }, { name: 'stage', label: 'Stage', type: 'select', required: true, fixed: STAGES, initial: 'stage_one' },
      { name: 'description', label: 'Approved policy text and criteria', as: 'textarea' }, { name: 'approval_reference', label: 'Approval reference' }] },
  versions: { key: 'policy-versions', label: 'Policy versions', idKey: 'policy_version_id', noun: 'policy version',
    filter: { param: 'placement_cycle', lookup: 'cycles', id: 'placement_cycle_id', label: (c) => `${c.cycle_name} (${c.academic_year})` },
    columns: [['policy_name', 'Policy'], ['stage', 'Stage', stageName], ['cycle_name', 'Cycle'], ['version_number', 'Version'], ['effective_from', 'From'], ['effective_to', 'To'], ['verification_status', 'Status', (v) => <Tag tone={TONE[v]}>{v}</Tag>]],
    fields: [{ name: 'eligibility_policy', label: 'Policy', type: 'select', required: true, options: (l) => opt(l.policies, 'eligibility_policy_id', (p) => `${p.policy_name} (${stageName(p.stage)})`) },
      { name: 'placement_cycle', label: 'Cycle', type: 'select', required: true, options: cycleOptions }, { name: 'version_number', label: 'Version number', type: 'number', min: '1', required: true },
      { name: 'effective_from', label: 'Effective from', type: 'date', required: true }, { name: 'effective_to', label: 'Effective to (optional)', type: 'date' },
      { name: 'policy_document_reference', label: 'Controlled source reference (required to verify)' },
      { name: 'verification_status', label: 'Status', type: 'select', required: true, fixed: [['unverified', 'Unverified'], ['verified', 'Verified']], initial: 'unverified' }] },
  selections: { key: 'selections', label: 'Recorded field selections', idKey: 'field_selection_id', noun: 'selection',
    filter: { param: 'placement_cycle', lookup: 'cycles', id: 'placement_cycle_id', label: (c) => `${c.cycle_name} (${c.academic_year})` },
    columns: [['student_number', 'Student'], ['student_name', 'Name'], ['cycle_name', 'Cycle'], ['field_name', 'Field selected'], ['source_reference', 'Source']],
    fields: [{ name: 'student', label: 'Student', type: 'select', required: true, options: (l) => opt(l.students, 'student_id', (s) => s.label) },
      { name: 'placement_cycle', label: 'Cycle', type: 'select', required: true, options: cycleOptions },
      { name: 'field', label: 'Field selected', type: 'select', required: true, options: (l) => opt(l.fieldList, 'field_id', (f) => `${f.cycle_name}: ${f.field_name}`) },
      { name: 'source_reference', label: 'Official reference' }] },
}

async function loadLookups() {
  const [cycles, policies, students, fieldList, optionList] = await Promise.all([
    listPlacement('cycles'), listPlacement('policies'), getStudentChoices(), listPlacement('fields'), listPlacement('engineering-options')])
  return { cycles, policies, students, fieldList, optionList }
}

function Tabs({ tabs, resources }) {
  const { data: lookups, error, loading, reload } = useAsync(loadLookups)
  const [tab, setTab] = useState(tabs[0])
  if (loading) return <Loading />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      {tabs.length > 1 && <div className="tabs" role="tablist">{tabs.map((t) => <button key={t} type="button" role="tab" aria-selected={t === tab} onClick={() => setTab(t)}>{resources[t].label}</button>)}</div>}
      <ResourceManager key={tab} api={api} resource={resources[tab]} lookups={lookups} refreshLookups={reload} />
    </>
  )
}

const pick = (...names) => Object.fromEntries(names.map((n) => [n, RESOURCES[n]]))

export function CyclesPage() {
  return (<><PageHead title="Placement Cycles" note="Selection cycles and their dates. Only one cycle can be open at a time, and a closed cycle cannot be reopened." /><Tabs tabs={['cycles']} resources={pick('cycles')} /></>)
}
export function FieldsPage() {
  return (<><PageHead title="Field Catalogue" note="Fields offered in Stage One, with their approved requirements. Also record the field each student officially selected." /><Tabs tabs={['fields', 'selections']} resources={pick('fields', 'selections')} /></>)
}
export function EngineeringPage() {
  return (<><PageHead title="Engineering Options" note="Programmes offered in Stage Two, for students who selected Pre-Engineering." /><Tabs tabs={['options']} resources={pick('options')} /></>)
}
export function PoliciesPage() {
  return (<><PageHead title="Policy Versions" note="Guidance is only produced from a policy version that is verified, has a source reference and is in effect." /><Tabs tabs={['versions', 'policies']} resources={pick('versions', 'policies')} /></>)
}

function ReviewDialog({ row, lookups, onClose, onSaved }) {
  const { data, error, loading } = useAsync(useCallback(() => getPlacementEvaluation(row.evaluation_id), [row.evaluation_id]))
  const existing = row.decision_id ? { status: row.decision_status } : null
  const [form, setForm] = useState({ decision_status: 'approved', item: '', official_reference: '' })
  const [err, setErr] = useState(null)
  const [busy, setBusy] = useState(false)
  const change = (e) => setForm((f) => ({ ...f, [e.target.name]: e.target.value }))
  const items = row.stage === 'stage_one'
    ? opt(lookups.fieldList, 'field_id', (f) => `${f.cycle_name}: ${f.field_name}`) : opt(lookups.optionList, 'engineering_option_id', (o) => `${o.cycle_name}: ${o.programme_name}`)
  const submit = async (e) => {
    e.preventDefault()
    setBusy(true)
    setErr(null)
    const body = { evaluation: row.evaluation_id, decision_status: form.decision_status, official_reference: form.official_reference || null,
      [row.stage === 'stage_one' ? 'field' : 'engineering_option']: form.item || null }
    try { await savePlacement('decisions', row.decision_id, row.decision_id ? { ...body, evaluation: undefined } : body); await onSaved('Official decision recorded.') } catch (x) { setErr(x.message); setBusy(false) }
  }
  return (
    <Dialog title={`Review ${row.student_number}, ${stageName(row.stage)}`} onClose={onClose}>
      {loading ? <Loading /> : error ? <LoadError error={error} /> : (
        <form className="dialog__form" onSubmit={submit}>
          <p><b>Advice from the system (not a decision):</b></p>
          {data.status === 'blocked' ? <ul>{data.snapshot.reasons.map((r) => <li key={r}>{r}</li>)}</ul> : (
            <>
              <p className="muted">Policy {data.policy}. Official results used: {data.snapshot.official_results.period ?? 'none recorded'}, cumulative GPA {data.snapshot.official_results.cumulative_gpa ?? 'not recorded'}.</p>
              <ul>{data.recommendations.map((r, i) => <li key={i}>{r.explanation}</li>)}</ul>
            </>
          )}
          {data.status === 'blocked' ? <Message tone="info">A blocked evaluation cannot be decided. The student can run it again once the missing information exists.</Message> : (
            <>
              {err && <Message>{err}</Message>}
              <Field as="select" label="Official decision" name="decision_status" value={form.decision_status} onChange={change}>
                <option value="approved">Approved</option><option value="not_approved">Not approved</option><option value="deferred">Deferred for review</option>
              </Field>
              <Field as="select" label={row.stage === 'stage_one' ? 'Official field' : 'Official engineering option'} name="item" value={form.item} onChange={change}>
                <option value="">None</option>{items.map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
              </Field>
              <Field label="Official decision reference" name="official_reference" value={form.official_reference} onChange={change} />
              <p className="muted">{existing ? 'This decision was deferred and can be updated once.' : 'An approved or not approved decision is final.'}</p>
              <div className="dialog__actions"><Button variant="outline" onClick={onClose}>Cancel</Button><Button type="submit" disabled={busy}>Record decision</Button></div>
            </>
          )}
        </form>
      )}
    </Dialog>
  )
}

function Review({ title, note, defaultStatus }) {
  const { data: lookups } = useAsync(loadLookups)
  const [stage, setStage] = useState('')
  const [status, setStatus] = useState(defaultStatus ?? '')
  const load = useCallback(() => listPlacement('evaluations', `?${new URLSearchParams(Object.fromEntries(Object.entries({ stage, status }).filter(([, v]) => v)))}`), [stage, status])
  const { data, error, loading, reload } = useAsync(load)
  const [open, setOpen] = useState(null)
  const [notice, setNotice] = useState(null)
  return (
    <>
      <PageHead title={title} note={note} />
      <Panel>
        <div className="panel-tools">
          <label className="date-filter">Stage
            <select aria-label="Filter by stage" value={stage} onChange={(e) => setStage(e.target.value)}><option value="">All</option>{STAGES.map(([v, l]) => <option key={v} value={v}>{l}</option>)}</select></label>
          <label className="date-filter">Result
            <select aria-label="Filter by result" value={status} onChange={(e) => setStatus(e.target.value)}><option value="">All</option><option value="completed">Completed</option><option value="blocked">Blocked</option></select></label>
        </div>
        {notice && <Message tone="success">{notice}</Message>}
        {error ? <LoadError error={error} onRetry={reload} /> : loading ? <Loading /> : data.length === 0 ? <p className="muted">No evaluations yet.</p> : (
          <table className="table table--stack">
            <thead><tr><th>Student</th><th>Stage</th><th>Evaluated</th><th>Policy</th><th>System result</th><th>Official decision</th><th><span className="sr-only">Actions</span></th></tr></thead>
            <tbody>{data.map((e) => (
              <tr key={e.evaluation_id}>
                <td data-label="Student">{e.student_number}, {e.student_name}</td><td data-label="Stage">{stageName(e.stage)}</td><td data-label="Evaluated">{formatDateTime(e.evaluated_at)}</td>
                <td data-label="Policy">{e.policy ?? '-'}</td>
                <td data-label="System result">{e.status === 'blocked' ? <Tag tone="warning">Blocked</Tag> : <Tag tone="estimate">Needs review</Tag>}</td>
                <td data-label="Official decision">{e.decision_status ? <Tag tone="good">{e.decision_status.replace('_', ' ')}</Tag> : <span className="muted">Not decided</span>}</td>
                <td className="actions">{lookups && e.status === 'completed' && (!e.decision_status || e.decision_status === 'deferred') &&
                  <Button variant="quiet" size="sm" onClick={() => setOpen(e)}>Review</Button>}</td>
              </tr>))}</tbody>
          </table>
        )}
        {open && lookups && <ReviewDialog row={open} lookups={lookups} onClose={() => setOpen(null)} onSaved={async (t) => { setOpen(null); await reload(); setNotice(t) }} />}
      </Panel>
    </>
  )
}

export const EvaluationsPage = () => <Review title="Eligibility Evaluations" note="Advice produced from verified policy. These are not decisions. Review one to record the official decision." />
export const DecisionsPage = () => <Review title="Official Decisions" note="Decisions are recorded here by authorized placement personnel only. Approved and not approved decisions are final." />

import { useCallback, useState } from 'react'
import '../admin/admin.css'
import { LoadError, Loading, PageHead, Panel, Tag } from '../../components/ui.jsx'
import GpaChart from '../../components/GpaChart.jsx'
import ReportTable from '../../components/ReportTable.jsx'
import { formatDate } from '../../config/format.js'
import { useAsync } from '../../hooks/useAsync.js'
import { getDepartmentDashboard, getDepartmentProgrammes, getDepartmentReport, getReportFilters } from '../../services/reports.js'

function Stat({ label, value }) {
  return <div className="stat"><span className="stat__value">{value ?? 'Not available'}</span><span className="stat__label">{label}</span></div>
}

export function DepartmentDashboard() {
  const { data, error, loading, reload } = useAsync(getDepartmentDashboard)
  if (loading) return <Loading label="Loading department summary" />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Department Dashboard" note={`${data.department.name}. Summary figures only, with no individual students.`} />
      <Panel title={data.open_period ? `Open period: ${data.open_period}` : 'No academic period is open'}>
        <div className="stats">
          <Stat label="Students" value={data.student_count} /><Stat label="Programmes" value={data.programme_count} />
          <Stat label="Registrations this period" value={data.registrations_in_open_period} /><Stat label="Courses this period" value={data.courses_in_open_period} />
          <Stat label="Average cumulative GPA (latest records)" value={data.average_cumulative_gpa} />
        </div>
        {!data.pass_mark_configured && <p className="muted">The pass mark is not configured, so pass counts are not shown in reports.</p>}
      </Panel>
    </>
  )
}

function useFilters() {
  return useAsync(getReportFilters)
}

export function DepartmentReports() {
  const { data, error, loading, reload } = useFilters()
  const [kind, setKind] = useState('registrations')
  if (loading) return <Loading />
  if (error) return <LoadError error={error} onRetry={reload} />
  const KINDS = [['registrations', 'Registrations and performance'], ['programmes', 'Programmes'], ['workload', 'Workload'], ['prediction-evaluation', 'Prediction evaluation']]
  const filters = [['period', 'Academic period', data.periods], ['programme', 'Programme', data.programmes], ...(kind === 'registrations' ? [['course', 'Course', data.courses]] : [])]
  return (
    <>
      <PageHead title="Academic Reports" note="Aggregated reports for your department. They list counts and averages, never individual students." />
      <div className="tabs" role="tablist">{KINDS.map(([k, l]) => <button key={k} type="button" role="tab" aria-selected={k === kind} onClick={() => setKind(k)}>{l}</button>)}</div>
      <Reporter key={kind} kind={kind} filters={kind === 'prediction-evaluation' ? [] : filters} />
    </>
  )
}

function Reporter({ kind, filters }) {
  const fetchReport = useCallback((params) => getDepartmentReport(kind, params), [kind])
  return <ReportTable fetchReport={fetchReport} path={`/department/reports/${kind}/`} name={`${kind}-report`} filters={filters} />
}

export function DepartmentProgrammes() {
  const { data, error, loading, reload } = useAsync(getDepartmentProgrammes)
  if (loading) return <Loading />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Programmes and Courses" note={`${data.department}. Programmes, their curriculum versions and courses.`} />
      {data.programmes.length === 0 && <p className="muted">No programmes yet.</p>}
      {data.programmes.map((p) => (
        <Panel key={p.programme_code} title={`${p.programme_code}, ${p.programme_name}`} note={`${p.student_count} students`}>
          {p.curricula.length === 0 ? <p className="muted">No curriculum version yet.</p> : p.curricula.map((v) => (
            <details key={v.version_name}>
              <summary>{v.version_name}, from {formatDate(v.effective_from)}{v.effective_to && ` to ${formatDate(v.effective_to)}`} ({v.courses.length} courses, {v.student_count} students)</summary>
              <table className="table table--compact">
                <thead><tr><th>Code</th><th>Course</th><th>Credits</th><th>Type</th><th>Year</th><th>Semester</th></tr></thead>
                <tbody>{v.courses.map((c) => <tr key={c.course_code}><td>{c.course_code}</td><td>{c.course_title}</td><td>{c.credit_hours}</td><td><Tag>{c.requirement_type}</Tag></td><td>{c.recommended_year ?? '-'}</td><td>{c.recommended_semester ?? '-'}</td></tr>)}</tbody>
              </table>
            </details>
          ))}
        </Panel>
      ))}
    </>
  )
}

export function DepartmentMonitoring() {
  const { data: f, error, loading, reload } = useFilters()
  const fetchReport = useCallback((params) => getDepartmentReport('monitoring', params), [])
  if (loading) return <Loading />
  if (error) return <LoadError error={error} onRetry={reload} />
  return (
    <>
      <PageHead title="Monitoring" note="Department-level trends from official results. Estimates are not included." />
      <ReportTable fetchReport={fetchReport} path="/department/reports/monitoring/" name="monitoring-report" filters={[['programme', 'Programme', f.programmes]]}>
        {(d) => {
          const points = d.rows.filter((r) => r[2] != null).map((r) => ({ label: r[0], semester_gpa: r[2] }))
          return points.length > 1 ? <GpaChart summaries={points} /> : null
        }}
      </ReportTable>
    </>
  )
}

import { LoadError, Loading, PageHead, Panel } from '../../components/ui.jsx'
import { useAsync } from '../../hooks/useAsync.js'
import { getStudentProfile } from '../../services/student.js'
import './student.css'

export default function ProfilePage() {
  const { data: p, error, loading, reload } = useAsync(getStudentProfile)
  if (loading) return <Loading label="Loading your profile" />
  if (error) return <LoadError error={error} onRetry={reload} />
  const rows = [
    ['Full name', p.full_name], ['Username', p.username], ['Email', p.email], ['Student number', p.student_number],
    ['Department', p.department_name], ['Programme', p.programme_name], ['Admission year', p.admission_year],
    ['Academic standing', p.academic_status], ['Curriculum version', p.curriculum_version ?? 'Not verified yet'],
  ]
  return (
    <>
      <PageHead title="My Profile" note="Your programme, department, and contact details. Ask an administrator to correct anything that is wrong." />
      <Panel>
        <dl className="profile">{rows.map(([k, v]) => <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>
      </Panel>
    </>
  )
}

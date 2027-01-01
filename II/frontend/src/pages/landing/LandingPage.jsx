import { useEffect } from 'react'
import { Link } from 'react-router-dom'
import { Brand, Button } from '../../components/ui.jsx'
import { homePathFor } from '../../config/navigation.js'
import { useAuth } from '../../context/AuthContext.jsx'
import HeroLake from './HeroLake.jsx'
import './landing.css'

const FEATURES = [
  ['Your own academic data', 'Enter your courses, marks, grades and deadlines. You can view, correct and delete everything you entered.'],
  ['An early estimate, with its reasons', 'Computer Science students can ask for an estimate of risk in a course, or of the semester GPA, with the main reasons behind it. An estimate is not a grade.'],
  ['Advice from rules', 'Advice on courses, workload, study plans, and the choice of a field or department. It comes from rules that people have reviewed, and it always shows the reasons. It is not learned from data.'],
  ['Workload before it piles up', 'Your credit load, busy weeks and schedule clashes, with suggestions on courses to keep, drop or add. You still add or drop courses through the university registration procedure.'],
]

const USERS = [
  ['Students', 'Enter marks, ask for estimates and advice, follow progress and the study plan, and read notifications.'],
  ['Registrar', 'Publishes the semester dates, the class and examination timetables, and the past entry points of fields and departments.'],
  ['Lecturers', 'See the course-level estimates and advice history of students in their own courses, to advise them in person.'],
  ['Department heads', 'Provide the curriculum of the department and label how difficult each course is. They do not see the estimates or advice of individual students.'],
]

export default function LandingPage() {
  const { user } = useAuth()
  const entry = user ? { to: homePathFor(user.role), label: 'Open my workspace' } : { to: '/login', label: 'Log in' }
  useEffect(() => { document.title = 'Academic Intelligence | Hawassa University' }, [])

  return (
    <div className="landing">
      <header className="landing__bar wrap">
        <Brand size={58} />
        <nav aria-label="Page"><a href="#features">What it does</a><a href="#users">Who uses it</a><a href="#selection">Selection advice</a><a href="#departments">Departments</a></nav>
        <Button as={Link} to={entry.to}>{entry.label}</Button>
      </header>

      <main>
        <section className="hero">
          <div className="hero__copy wrap">
            <h1>See where you stand before the semester ends</h1>
            <p>Enter your marks, get an early estimate with its reasons, and receive advice on courses, workload, study plans, and the choice of a field or department.</p>
            <div className="hero__actions"><Button as={Link} to={entry.to} size="lg">{entry.label}</Button><Button as="a" href="#features" variant="outline" size="lg">What it does</Button></div>
          </div>
          <HeroLake />
        </section>

        <section id="features" className="features wrap">
          <h2>What it does</h2>
          <dl>{FEATURES.map(([t, d]) => <div key={t}><dt>{t}</dt><dd>{d}</dd></div>)}</dl>
        </section>

        <section id="users" className="features wrap features--users">
          <h2>Who uses it</h2>
          <dl>{USERS.map(([t, d]) => <div key={t}><dt>{t}</dt><dd>{d}</dd></div>)}</dl>
        </section>

        <section className="truth">
          <div className="wrap truth__in">
            <div><h2>Estimates never look like grades</h2><p>The results you enter are drawn solid. Estimates are drawn dashed, state what they are based on, and are there to start a conversation with your lecturer or the responsible person. A prediction is never the only reason for a decision about you.</p></div>
            <div className="truth__pair">
              <div className="truth__card"><span>Entered by you</span><strong>Your own marks and grades</strong><p>Student-reported, not an official record</p></div>
              <div className="truth__card truth__card--estimate"><span>Estimate</span><strong>Calculated by the system</strong><p>May be wrong, and never changes your data</p></div>
            </div>
          </div>
        </section>

        <section id="selection" className="selection wrap">
          <h2>Choosing a field or a department</h2>
          <ol>
            <li><h3>First-year students: a field</h3><p>Compare fields using your Grade 12 and first-semester results, your interests, strengths and weaknesses.</p></li>
            <li><h3>Pre-Engineering students: a department</h3><p>Compare the departments using your second-semester results (and the first where it matters), and your interests, strengths and weaknesses.</p></li>
          </ol>
          <p className="selection__note">This is advice only, with the reasons for and against each option. The system does not decide placement.</p>
        </section>

        <section id="departments" className="departments wrap">
          <h2>Where it starts</h2>
          <div className="scope">
            <div className="scope__card">
              <h3>Computer Science</h3>
              <p>Prediction starts with Computer Science. Computer Science students also receive advice, workload support and study plans.</p>
            </div>
            <div className="scope__card">
              <h3>Information Technology and Information Systems</h3>
              <p>IT and IS students receive advice and workload support now. Prediction is not offered to them yet.</p>
            </div>
          </div>
          <p className="scope__limits"><strong>What the system does not do.</strong> It does not decide placement, and it does not add or drop courses. Those decisions stay with the university.</p>
        </section>
      </main>

      <footer className="landing__foot"><div className="wrap"><Brand size={52} inverse /><p>Faculty of Informatics, Institute of Technology, Hawassa University, Ethiopia</p></div></footer>
    </div>
  )
}

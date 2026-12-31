import { useEffect } from 'react'
import { Link } from 'react-router-dom'
import { Check, Minus } from 'lucide-react'
import { Brand, Button } from '../../components/ui.jsx'
import { homePathFor } from '../../config/navigation.js'
import { useAuth } from '../../context/AuthContext.jsx'
import HeroLake from './HeroLake.jsx'
import './landing.css'

const FEATURES = [
  ['Your own academic data', 'Enter your courses, marks, grades and deadlines. You can view, correct and delete everything you entered.'],
  ['Early warning, with reasons', 'Course-level risk and semester GPA estimates, each with the main risk indicators behind it. Estimates start a conversation; they decide nothing.'],
  ['Workload before it piles up', 'Credit load, deadlines, and schedule clashes for the courses you are taking.'],
  ['Advice with its reasons', 'Advice from curriculum rules and your own data, always with the rule it is based on. Unclear cases are referred to a lecturer or the responsible person.'],
]

const AVAILABILITY = [
  ['Your data, history and progress', true, true, true],
  ['Advice from curriculum rules', true, true, true],
  ['Workload analysis', true, true, true],
  ['Performance prediction and early warning', true, false, false],
  ['Study planning', true, false, false],
]

export default function LandingPage() {
  const { user } = useAuth()
  const entry = user ? { to: homePathFor(user.role), label: 'Open my workspace' } : { to: '/login', label: 'Log in' }
  useEffect(() => { document.title = 'Academic Intelligence | Hawassa University' }, [])

  return (
    <div className="landing">
      <header className="landing__bar wrap">
        <Brand size={58} />
        <nav aria-label="Page"><a href="#features">What it does</a><a href="#selection">Selection advice</a><a href="#departments">Departments</a></nav>
        <Button as={Link} to={entry.to}>{entry.label}</Button>
      </header>

      <main>
        <section className="hero">
          <div className="hero__copy wrap">
            <h1>See where you stand before the semester ends</h1>
            <p>Your own academic data, early warning, workload, study planning, and field-selection advice for Hawassa University students.</p>
            <div className="hero__actions"><Button as={Link} to={entry.to} size="lg">{entry.label}</Button><Button as="a" href="#features" variant="outline" size="lg">What it does</Button></div>
          </div>
          <HeroLake />
        </section>

        <section id="features" className="features wrap">
          <h2>What you can do here</h2>
          <dl>{FEATURES.map(([t, d]) => <div key={t}><dt>{t}</dt><dd>{d}</dd></div>)}</dl>
        </section>

        <section className="truth">
          <div className="wrap truth__in">
            <div><h2>Estimates never look like grades</h2><p>The results you enter are drawn solid. Estimates are drawn dashed, state what they are based on, and are there to start a conversation with your lecturer or the responsible person. A prediction is never the only reason for a decision about you.</p></div>
            <div className="truth__pair">
              <div className="truth__card"><span>Entered by you</span><strong>Your own marks and grades</strong><p>Student-reported, never an official record</p></div>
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
          <p className="selection__note">This is advice only, with the reasons for and against each option. It is not a placement decision.</p>
        </section>

        <section id="departments" className="departments wrap">
          <h2>What each department gets first</h2>
          <div className="table-scroll">
            <table className="table">
              <thead><tr><th scope="col">Service</th><th scope="col">Computer Science</th><th scope="col">Information Technology</th><th scope="col">Information Systems</th></tr></thead>
              <tbody>
                {AVAILABILITY.map(([name, ...on]) => (
                  <tr key={name}><th scope="row">{name}</th>{on.map((v, i) => <td key={i}>{v ? <span className="yes"><Check size={18} aria-hidden="true" />Available</span> : <span className="no"><Minus size={18} aria-hidden="true" />Not yet</span>}</td>)}</tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      </main>

      <footer className="landing__foot"><div className="wrap"><Brand size={52} inverse /><p>Faculty of Informatics, Institute of Technology, Hawassa University, Ethiopia</p></div></footer>
    </div>
  )
}

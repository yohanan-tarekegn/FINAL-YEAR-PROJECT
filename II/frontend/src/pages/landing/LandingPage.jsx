import { useEffect } from 'react'
import { Link } from 'react-router-dom'
import { Check, Minus } from 'lucide-react'
import { Brand, Button } from '../../components/ui.jsx'
import { homePathFor } from '../../config/navigation.js'
import { useAuth } from '../../context/AuthContext.jsx'
import HeroLake from './HeroLake.jsx'
import './landing.css'

const FEATURES = [
  ['Progress against your curriculum', 'See completed, repeated, and remaining courses, checked against the curriculum version you follow.'],
  ['Workload before it piles up', 'Credit load, deadlines, and exam clashes for the courses you are registered in.'],
  ['A study plan you control', 'Enter your tasks and free hours, get a suggested schedule, then change anything.'],
  ['Advice with its reasons', 'Prerequisite and programme rules are checked for you. Unclear cases go to your advisor.'],
]

const AVAILABILITY = [
  ['Records and progress', true, true, true],
  ['Rule-based guidance', true, true, true],
  ['Performance estimates', true, false, false],
  ['Full workload analysis', true, false, false],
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
        <nav aria-label="Page"><a href="#features">What it does</a><a href="#selection">Field selection</a><a href="#departments">Departments</a></nav>
        <Button as={Link} to={entry.to}>{entry.label}</Button>
      </header>

      <main>
        <section className="hero">
          <div className="hero__copy wrap">
            <h1>See where you stand before the semester ends</h1>
            <p>Records, workload, study planning, and field-selection guidance for Hawassa University students and staff.</p>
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
            <div><h2>Estimates never look like grades</h2><p>Official results come from university records and are drawn solid. Estimates are drawn dashed, state what they are based on, and are there to start a conversation with your advisor.</p></div>
            <div className="truth__pair">
              <div className="truth__card"><span>Official result</span><strong>Recorded by the university</strong><p>Final grades, GPA, and standing</p></div>
              <div className="truth__card truth__card--estimate"><span>Estimate</span><strong>Calculated by the system</strong><p>May be wrong, and never changes a record</p></div>
            </div>
          </div>
        </section>

        <section id="selection" className="selection wrap">
          <h2>Choosing a field, in two stages</h2>
          <ol>
            <li><h3>Stage One: your field</h3><p>All eligible students compare the fields open in the current placement cycle, using their preferences and the verified university policy.</p></li>
            <li><h3>Stage Two: your Engineering programme</h3><p>Opens only for students who selected Pre-Engineering and must choose a specific programme.</p></li>
          </ol>
          <p className="selection__note">Guidance is advisory. The university makes every placement decision.</p>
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

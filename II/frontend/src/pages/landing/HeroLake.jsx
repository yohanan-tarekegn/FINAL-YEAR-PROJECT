// The water of Lake Hawassa doubles as a results chart: the shoreline is solid where results
// are recorded and dashed where the semester is still open. Illustration only, not real data.
const DONE = [[0, 214], [150, 190], [330, 206], [520, 150], [700, 166], [880, 112]]
const OPEN = [[880, 112], [1130, 84], [1440, 66]]
const path = (pts) => pts.map(([x, y], i) => `${i ? 'L' : 'M'}${x} ${y}`).join(' ')

export default function HeroLake() {
  return (
    <figure className="lake">
      <svg viewBox="0 0 1440 360" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A line of semester results, solid for recorded results and dashed for the semester in progress, drawn as the shore of a lake.">
        <path d="M0 214 L150 190 L330 206 L520 150 L700 166 L880 112 L1130 84 L1440 66 V360 H0Z" className="lake__far" />
        <path d="M0 262 C240 244 420 270 700 252 S1180 226 1440 236 V360 H0Z" className="lake__mid" />
        <path d="M0 312 C260 300 520 322 800 306 S1240 292 1440 300 V360 H0Z" className="lake__near" />
        <path d={path(DONE)} className="lake__line" />
        <path d={path(OPEN)} className="lake__line lake__line--open" />
        {DONE.slice(1).map(([x, y]) => <circle key={x} cx={x} cy={y} r="8" className="lake__dot" />)}
        <circle cx="1130" cy="84" r="8" className="lake__dot lake__dot--open" />
      </svg>
      <figcaption><span className="lake__label lake__label--done">Recorded results</span><span className="lake__label lake__label--open">This semester, estimated</span></figcaption>
    </figure>
  )
}

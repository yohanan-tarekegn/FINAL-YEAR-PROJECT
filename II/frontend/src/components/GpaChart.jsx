import { useMemo } from 'react'
import { CategoryScale, Chart, LineElement, LinearScale, PointElement, Tooltip } from 'chart.js'
import { Line } from 'react-chartjs-2'

Chart.register(CategoryScale, LinearScale, PointElement, LineElement, Tooltip)

const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim()

// Solid line = results entered by the student. Dashed line and hollow point = estimate.
// compact: short labels (23/24 I), flat axis text and a lower plot, for small spaces such as the dashboard.
const short = (l) => l.replace(/^\d{2}(\d{2})\/(\d{2}) Semester (I+)$/, '$1/$2 $3')

export default function GpaChart({ summaries, estimate, compact = false }) {
  const { data, options } = useMemo(() => {
    const entered = css('--chart-entered'), est = css('--chart-estimate'), ink = css('--ink-soft'), surface = css('--surface')
    const labels = [...summaries.map((s) => s.label), ...(estimate ? [estimate.label] : [])].map((l) => (compact ? short(l) : l))
    const values = summaries.map((s) => s.semester_gpa)
    const base = { borderWidth: 2.5, pointRadius: 5, pointHoverRadius: 7, pointHitRadius: 18, pointBorderWidth: 2, tension: 0 }
    const datasets = [{ ...base, label: 'Entered by you', data: values, borderColor: entered, pointBackgroundColor: entered, pointBorderColor: surface }]
    if (estimate) {
      datasets.push({
        ...base, label: 'Estimate', borderColor: est, borderDash: [6, 5], pointBackgroundColor: surface, pointBorderColor: est,
        data: [...values.map((v, i) => (i === values.length - 1 ? v : null)), estimate.predicted_value],
        pointRadius: labels.map((_, i) => (i === labels.length - 1 ? 6 : 0)),
        pointHitRadius: labels.map((_, i) => (i === labels.length - 1 ? 18 : 0)),
      })
    }
    const font = { family: css('--font-body'), size: 14 }
    return {
      data: { labels, datasets },
      options: {
        responsive: true, maintainAspectRatio: false, animation: false,
        layout: { padding: { top: 8, right: 14 } },
        interaction: { mode: 'nearest', intersect: true },
        scales: {
          x: { grid: { display: false }, border: { color: css('--line') }, ticks: { color: ink, font, ...(compact ? { maxRotation: 0, autoSkip: false } : {}) } },
          y: { min: 2, max: 4, grid: { color: css('--line-soft') }, border: { display: false }, ticks: { stepSize: 0.5, color: ink, font, callback: (v) => v.toFixed(1) } },
        },
        plugins: {
          tooltip: {
            displayColors: false, backgroundColor: css('--ink'), padding: 10, titleFont: font, bodyFont: font,
            callbacks: { label: (c) => `${c.dataset.label}: ${c.dataset.label === 'Estimate' ? 'about ' + c.parsed.y.toFixed(1) : c.parsed.y.toFixed(2)}` },
          },
        },
      },
    }
  }, [summaries, estimate, compact])

  return (
    <div className="gpa-chart">
      <ul className="legend">
        <li><span className="legend__line" />Entered by you</li>
        {estimate && <li><span className="legend__line legend__line--estimate" />Estimate, not a grade</li>}
      </ul>
      <div className={`gpa-chart__plot${compact ? ' gpa-chart__plot--compact' : ''}`}><Line data={data} options={options} role="img" aria-label="Semester GPA by semester. The same values are listed in the table below." /></div>
      <details className="as-table">
        <summary>View as a table</summary>
        <table className="table table--compact">
          <thead><tr><th>Semester</th><th className="num">GPA</th><th>Type</th></tr></thead>
          <tbody>
            {summaries.map((s) => <tr key={s.label}><td>{s.label}</td><td className="num">{s.semester_gpa.toFixed(2)}</td><td>Entered by you</td></tr>)}
            {estimate && <tr><td>{estimate.label}</td><td className="num">about {estimate.predicted_value.toFixed(1)}</td><td>Estimate</td></tr>}
          </tbody>
        </table>
      </details>
    </div>
  )
}

import { useRef, useState } from 'react'
import { Upload } from 'lucide-react'
import { Button, Message, Panel } from './ui.jsx'

// A CSV file is checked first (nothing is saved), then loaded only when the person confirms. A file with any problem saves nothing.
// `send(file, mode)` returns the server answer; `columns` names the preview columns [key, heading].
export default function UploadPanel({ title, note, templateHref, send, columns, confirmLabel, onDone }) {
  const input = useRef(null)
  const [file, setFile] = useState(null)
  const [result, setResult] = useState(null)
  const [busy, setBusy] = useState(false)

  const run = async (mode) => {
    setBusy(true)
    try {
      const out = await send(file, mode)
      if (mode === 'publish') { setResult(null); setFile(null); if (input.current) input.current.value = ''; await onDone(out) } else setResult({ ok: true, ...out })
    } catch (err) {
      setResult({ ok: false, detail: err.message, errors: err.details?.errors ?? [] })
    } finally { setBusy(false) }
  }
  const choose = (e) => { setFile(e.target.files[0] ?? null); setResult(null) }

  return (
    <Panel title={title} note={note} action={templateHref && <a className="btn btn--quiet btn--sm" href={templateHref} download>Download template</a>}>
      <div className="upload">
        <input ref={input} type="file" accept=".csv,text/csv" aria-label="CSV file" onChange={choose} />
        <Button variant="outline" icon={Upload} disabled={!file || busy} onClick={() => run('check')}>Check file</Button>
      </div>
      {result && !result.ok && (
        <div>
          <Message>{result.detail}</Message>
          {result.errors.length > 0 && (
            <ul className="upload__errors">{result.errors.map((e, i) => <li key={i}>{e.row ? <strong>Row {e.row}: </strong> : null}{e.message}</li>)}</ul>
          )}
        </div>
      )}
      {result?.ok && (
        <div>
          <Message tone="success">The file is valid: {result.count} row(s). Nothing is saved until you confirm.</Message>
          <div className="table-scroll"><table className="table table--compact">
            <thead><tr>{columns.map(([, h]) => <th key={h}>{h}</th>)}</tr></thead>
            <tbody>{result.preview.map((r) => <tr key={r.row}>{columns.map(([k]) => <td key={k}>{Array.isArray(r[k]) ? r[k].join(', ') : typeof r[k] === 'boolean' ? (r[k] ? 'Yes' : 'No') : String(r[k] ?? '')}</td>)}</tr>)}</tbody>
          </table></div>
          <Button disabled={busy} onClick={() => run('publish')}>{confirmLabel}</Button>
        </div>
      )}
    </Panel>
  )
}

import { Link } from 'react-router-dom'
import { Brand, Button } from '../components/ui.jsx'

export default function NotFoundPage() {
  return (
    <main className="lone"><Brand /><h1>Page not found</h1><p>The address may be wrong, or the page may have moved.</p><Button as={Link} to="/">Go to the home page</Button></main>
  )
}

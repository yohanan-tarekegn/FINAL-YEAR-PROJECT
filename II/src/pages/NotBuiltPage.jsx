import { PageHead } from '../components/ui.jsx'

// Shown for menu items whose page has not been written yet. Replace it in App.jsx.
export default function NotBuiltPage({ item }) {
  const Icon = item.icon
  return (
    <>
      <PageHead title={item.label} />
      <div className="empty"><Icon size={30} aria-hidden="true" /><h2>This page is not built yet</h2><p>It will show: {item.about.charAt(0).toLowerCase() + item.about.slice(1)}</p></div>
    </>
  )
}

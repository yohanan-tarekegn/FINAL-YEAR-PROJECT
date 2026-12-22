import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, process.cwd(), '')
  return {
    plugins: [react()],
    server: {
      // The browser sees one site, so Django session cookies and CSRF work in development.
      proxy: { '/api': { target: env.DEV_API_TARGET || 'http://localhost:8000', changeOrigin: false } },
    },
  }
})

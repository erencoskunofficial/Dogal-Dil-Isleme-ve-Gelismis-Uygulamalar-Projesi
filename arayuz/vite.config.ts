import tailwindcss from '@tailwindcss/vite'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// Geliştirme: `npm run dev` → http://127.0.0.1:5173, /api istekleri FastAPI'ye (8000) gider.
// Üretim: `npm run build` → dist/, FastAPI tarafından / adresinde sunulur.
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    host: '127.0.0.1',
    proxy: { '/api': { target: 'http://127.0.0.1:8000', changeOrigin: true } },
  },
})

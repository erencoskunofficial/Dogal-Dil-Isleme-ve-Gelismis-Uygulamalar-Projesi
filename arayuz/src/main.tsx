import { StrictMode, useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import { api, type Oturum } from './api.ts'
import App from './App.tsx'
import { GirisEkrani } from './components/GirisEkrani.tsx'
import './index.css'

/** Giriş kapısı: sunucu giriş istiyorsa ve oturum yoksa giriş ekranı, varsa uygulama. */
function Kapi() {
  const [oturum, setOturum] = useState<Oturum | null>(null)

  const yenile = () => api.oturum().then(setOturum).catch(() => setOturum({ giris_gerekli: false, girildi: true, kullanici: null }))
  useEffect(() => {
    yenile()
    const dustu = () => setOturum((o) => (o ? { ...o, girildi: false } : o))
    addEventListener('oturum-dustu', dustu)
    return () => removeEventListener('oturum-dustu', dustu)
  }, [])

  if (!oturum) return null
  if (oturum.giris_gerekli && !oturum.girildi) return <GirisEkrani girildi={yenile} />
  return <App cikis={oturum.giris_gerekli ? async () => { await api.cikis(); yenile() } : undefined} />
}

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <Kapi />
  </StrictMode>,
)

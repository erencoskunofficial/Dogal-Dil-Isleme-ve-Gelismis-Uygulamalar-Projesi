import { Eye, EyeOff, Loader2, LogIn, Scale } from 'lucide-react'
import { useState } from 'react'
import { api } from '../api'

export function GirisEkrani({ girildi }: { girildi: () => void }) {
  const [kullanici, setKullanici] = useState('admin')
  const [sifre, setSifre] = useState('')
  const [goster, setGoster] = useState(false)
  const [hata, setHata] = useState<string | null>(null)
  const [bekliyor, setBekliyor] = useState(false)

  const gonder = async (e: React.FormEvent) => {
    e.preventDefault()
    setHata(null)
    setBekliyor(true)
    try {
      await api.giris(kullanici, sifre)
      girildi()
    } catch (err) {
      setHata((err as Error).message)
      setSifre('')
    } finally {
      setBekliyor(false)
    }
  }

  return (
    <div className="relative flex min-h-full items-center justify-center overflow-hidden px-4 py-10">
      <div className="pointer-events-none absolute -top-40 left-1/2 size-[36rem] -translate-x-1/2 rounded-full
        bg-marka-500/15 blur-3xl dark:bg-marka-500/10" />
      <form onSubmit={gonder}
        className="belir relative w-full max-w-sm rounded-2xl border border-slate-200 bg-white/90 p-7 shadow-xl
          shadow-slate-900/5 backdrop-blur dark:border-slate-800 dark:bg-slate-900/80 dark:shadow-black/40">
        <div className="flex flex-col items-center text-center">
          <div className="flex size-12 items-center justify-center rounded-2xl bg-gradient-to-br from-marka-400 to-marka-700
            text-white shadow-lg shadow-marka-900/20"><Scale className="size-6" /></div>
          <h1 className="mt-4 text-xl font-semibold tracking-tight text-slate-900 dark:text-white">Mevzuat Asistanı</h1>
          <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">Devam etmek için giriş yapın</p>
        </div>

        <label className="mt-7 block text-xs font-medium text-slate-600 dark:text-slate-300" htmlFor="kullanici">
          Kullanıcı adı
        </label>
        <input id="kullanici" value={kullanici} onChange={(e) => setKullanici(e.target.value)} autoComplete="username"
          autoCapitalize="none" required
          className="mt-1.5 w-full rounded-xl border border-slate-200 bg-white px-3.5 py-2.5 text-sm outline-none transition
            focus:border-marka-400 focus:ring-4 focus:ring-marka-400/15 dark:border-slate-700 dark:bg-slate-950" />

        <label className="mt-4 block text-xs font-medium text-slate-600 dark:text-slate-300" htmlFor="sifre">Şifre</label>
        <div className="relative mt-1.5">
          <input id="sifre" type={goster ? 'text' : 'password'} value={sifre} onChange={(e) => setSifre(e.target.value)}
            autoComplete="current-password" autoFocus required
            className="w-full rounded-xl border border-slate-200 bg-white py-2.5 pl-3.5 pr-10 text-sm outline-none transition
              focus:border-marka-400 focus:ring-4 focus:ring-marka-400/15 dark:border-slate-700 dark:bg-slate-950" />
          <button type="button" onClick={() => setGoster(!goster)} aria-label={goster ? 'Şifreyi gizle' : 'Şifreyi göster'}
            className="absolute right-2 top-1/2 -translate-y-1/2 rounded-md p-1.5 text-slate-400 hover:text-slate-700
              dark:hover:text-slate-200">
            {goster ? <EyeOff className="size-4" /> : <Eye className="size-4" />}
          </button>
        </div>

        {hata && <p role="alert" className="mt-3 text-sm text-rose-600 dark:text-rose-400">{hata}</p>}

        <button type="submit" disabled={bekliyor || !sifre}
          className="mt-6 flex w-full items-center justify-center gap-2 rounded-xl bg-marka-600 px-4 py-2.5 text-sm
            font-medium text-white shadow-sm shadow-marka-900/20 transition hover:bg-marka-700 disabled:opacity-60">
          {bekliyor ? <Loader2 className="size-4 animate-spin" /> : <LogIn className="size-4" />}
          Giriş yap
        </button>
        <p className="mt-5 text-center text-[11px] leading-5 text-slate-400">
          Bankacılık mevzuatı üzerinde kaynak atıflı soru-cevap · 13 resmî belge
        </p>
      </form>
    </div>
  )
}

import { Loader2, Minimize2 } from 'lucide-react'
import { useEffect, useRef, useState } from 'react'
import type { Baglam } from '../api'
import { tokenYaz } from '../yardimci'

type Props = { baglam: Baglam | null; sikistir: () => Promise<void>; mesgul: boolean }

/** Sohbet bağlamının doluluğu: halka + açılır ayrıntı ve elle sıkıştırma. */
export function BaglamGostergesi({ baglam, sikistir, mesgul }: Props) {
  const [acik, setAcik] = useState(false)
  const [calisiyor, setCalisiyor] = useState(false)
  const [hata, setHata] = useState<string | null>(null)
  const kutu = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (!acik) return
    const kapat = (e: MouseEvent) => { if (!kutu.current?.contains(e.target as Node)) setAcik(false) }
    document.addEventListener('mousedown', kapat)
    return () => document.removeEventListener('mousedown', kapat)
  }, [acik])

  if (!baglam) return null
  const oran = baglam.oran
  const renk = oran >= baglam.esik ? 'text-rose-500' : oran >= 0.5 ? 'text-amber-500' : 'text-marka-500'
  const C = 2 * Math.PI * 9

  return (
    <div className="relative" ref={kutu}>
      <button type="button" onClick={() => setAcik(!acik)} title="Bağlam doluluğu"
        className="flex items-center gap-2 rounded-lg px-2 py-1.5 text-xs text-slate-500 transition hover:bg-slate-100
          dark:text-slate-400 dark:hover:bg-slate-800">
        <svg viewBox="0 0 24 24" className="size-5 -rotate-90">
          <circle cx="12" cy="12" r="9" fill="none" strokeWidth="3" className="stroke-slate-200 dark:stroke-slate-700" />
          <circle cx="12" cy="12" r="9" fill="none" strokeWidth="3" strokeLinecap="round"
            className={`stroke-current transition-all duration-500 ${renk}`}
            strokeDasharray={`${Math.max(oran * C, 0.5)} ${C}`} />
        </svg>
        <span className="hidden tabular-nums sm:inline">%{Math.round(oran * 100)}</span>
      </button>
      {acik && (
        <div className="belir absolute right-0 top-full z-30 mt-2 w-72 rounded-xl border border-slate-200 bg-white p-4
          text-sm shadow-xl dark:border-slate-700 dark:bg-slate-900">
          <div className="font-medium text-slate-800 dark:text-slate-100">Bağlam penceresi</div>
          <div className="mt-2 h-2 overflow-hidden rounded-full bg-slate-100 dark:bg-slate-800">
            <div className={`h-full rounded-full bg-current transition-all ${renk}`} style={{ width: `${Math.max(oran * 100, 1)}%` }} />
          </div>
          <div className="mt-1.5 flex justify-between text-xs tabular-nums text-slate-500 dark:text-slate-400">
            <span>{tokenYaz(baglam.kullanilan)} / {tokenYaz(baglam.pencere)} token</span>
            <span>%{Math.round(oran * 100)}</span>
          </div>
          <p className="mt-3 text-xs leading-5 text-slate-500 dark:text-slate-400">
            Asistan bu sohbetteki mesajları hatırlar. Doluluk %{Math.round(baglam.esik * 100)}'e ulaşınca eski mesajlar
            otomatik olarak özetlenir; özet sohbette bir ayraç olarak görünür.
          </p>
          {hata && <p className="mt-2 text-xs text-rose-600">{hata}</p>}
          <button type="button" disabled={mesgul || calisiyor}
            onClick={async () => {
              setHata(null); setCalisiyor(true)
              try { await sikistir(); setAcik(false) } catch (e) { setHata((e as Error).message) } finally { setCalisiyor(false) }
            }}
            className="mt-3 inline-flex w-full items-center justify-center gap-2 rounded-lg border border-slate-200 px-3 py-2
              text-xs font-medium text-slate-700 transition hover:border-marka-400 hover:text-marka-700 disabled:opacity-50
              dark:border-slate-700 dark:text-slate-200 dark:hover:text-marka-300">
            {calisiyor ? <Loader2 className="size-3.5 animate-spin" /> : <Minimize2 className="size-3.5" />}
            Şimdi sıkıştır
          </button>
        </div>
      )}
    </div>
  )
}

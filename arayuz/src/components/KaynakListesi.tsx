import { BookOpen, ChevronDown, ExternalLink } from 'lucide-react'
import { useState } from 'react'
import type { Kaynak } from '../api'
import { kaynakYeri, resmiBaglanti } from '../yardimci'

type Props = { kaynaklar: Kaynak[]; mesajAnahtari: string; vurgulu: number | null; acik: boolean; ac: (a: boolean) => void }

export function KaynakListesi({ kaynaklar, mesajAnahtari, vurgulu, acik, ac }: Props) {
  if (!kaynaklar.length) return null
  return (
    <div className="mt-3">
      <button
        type="button"
        onClick={() => ac(!acik)}
        className="group inline-flex items-center gap-2 rounded-full border border-slate-200 bg-slate-50 py-1 pl-2 pr-3
          text-xs font-medium text-slate-600 transition hover:border-marka-300 hover:text-marka-700
          dark:border-slate-700/70 dark:bg-slate-800/50 dark:text-slate-300 dark:hover:text-marka-300"
      >
        <BookOpen className="size-3.5" />
        {kaynaklar.length} kaynak
        <span className="flex -space-x-1">
          {[...new Set(kaynaklar.map((k) => k.belge_kisa_ad ?? k.belge_id))].slice(0, 3).map((ad) => (
            <span key={ad} className="hidden max-w-28 truncate rounded-full bg-white px-1.5 py-px text-[10px] ring-1
              ring-slate-200 sm:inline dark:bg-slate-900 dark:ring-slate-700">{ad}</span>
          ))}
        </span>
        <ChevronDown className={`size-3.5 transition ${acik ? 'rotate-180' : ''}`} />
      </button>
      {acik && (
        <div className="belir mt-2 grid gap-2 sm:grid-cols-2">
          {kaynaklar.map((k) => <KaynakKarti key={k.chunk_id} k={k} id={`${mesajAnahtari}-k${k.sira}`} vurgulu={vurgulu === k.sira} />)}
        </div>
      )}
    </div>
  )
}

function KaynakKarti({ k, id, vurgulu }: { k: Kaynak; id: string; vurgulu: boolean }) {
  const [genis, setGenis] = useState(false)
  const url = resmiBaglanti(k)
  return (
    <div
      id={id}
      className={`rounded-xl border bg-white p-3 text-sm transition dark:bg-slate-900/60
        ${vurgulu ? 'border-marka-400 ring-2 ring-marka-400/40' : 'border-slate-200 dark:border-slate-800'}`}
    >
      <div className="flex items-start gap-2">
        <span className="mt-0.5 flex size-5 shrink-0 items-center justify-center rounded-md bg-marka-600 text-[11px]
          font-semibold text-white">{k.sira}</span>
        <div className="min-w-0 flex-1">
          <div className="truncate font-medium text-slate-800 dark:text-slate-100" title={k.belge_ad}>
            {k.belge_kisa_ad ?? k.belge_ad}
          </div>
          <div className="text-xs text-slate-500 dark:text-slate-400">
            {kaynakYeri(k)}{k.baslik ? ` · ${k.baslik}` : ''}
          </div>
        </div>
        {url && (
          <a href={url} target="_blank" rel="noreferrer" title="Resmî metni aç"
            className="shrink-0 rounded-md p-1 text-slate-400 transition hover:bg-slate-100 hover:text-marka-700
              dark:hover:bg-slate-800 dark:hover:text-marka-300">
            <ExternalLink className="size-3.5" />
          </a>
        )}
      </div>
      <p className={`mt-2 whitespace-pre-line text-[13px] leading-relaxed text-slate-600 dark:text-slate-300
        ${genis ? '' : 'line-clamp-3'}`}>{k.metin}</p>
      {k.metin.length > 180 && (
        <button type="button" onClick={() => setGenis(!genis)}
          className="mt-1 text-xs font-medium text-marka-700 hover:underline dark:text-marka-400">
          {genis ? 'Daha az göster' : 'Tamamını göster'}
        </button>
      )}
    </div>
  )
}

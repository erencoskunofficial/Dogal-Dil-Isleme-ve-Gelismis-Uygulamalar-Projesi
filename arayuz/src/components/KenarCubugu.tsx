import { Check, LogOut, MessageSquare, Moon, PanelLeftClose, Pencil, Plus, Scale, Search, Sun, Trash2, X } from 'lucide-react'
import { useMemo, useState } from 'react'
import type { SohbetOzeti } from '../api'
import { grupla } from '../yardimci'

type Props = {
  sohbetler: SohbetOzeti[]
  aktif: string | null
  yeni: () => void
  sec: (id: string) => void
  adlandir: (id: string, baslik: string) => void
  sil: (id: string) => void
  kapat: () => void
  koyu: boolean
  temaDegistir: () => void
  cikis?: () => void
}

export function KenarCubugu({ sohbetler, aktif, yeni, sec, adlandir, sil, kapat, koyu, temaDegistir, cikis }: Props) {
  const [arama, setArama] = useState('')
  const gruplar = useMemo(() => {
    const a = arama.trim().toLocaleLowerCase('tr')
    return grupla(a ? sohbetler.filter((s) => s.baslik.toLocaleLowerCase('tr').includes(a)) : sohbetler)
  }, [sohbetler, arama])

  return (
    <aside className="flex h-full w-72 flex-col border-r border-slate-200 bg-slate-50/80 backdrop-blur
      dark:border-slate-800 dark:bg-[#0d1526]">
      <div className="flex items-center justify-between px-4 pb-2 pt-4">
        <div className="flex items-center gap-2.5">
          <div className="flex size-8 items-center justify-center rounded-lg bg-gradient-to-br from-marka-500 to-marka-700
            text-white shadow-sm"><Scale className="size-4" /></div>
          <div className="leading-tight">
            <div className="text-sm font-semibold text-slate-900 dark:text-white">Mevzuat Asistanı</div>
            <div className="text-[11px] text-slate-500 dark:text-slate-400">Bankacılık mevzuatı · 13 belge</div>
          </div>
        </div>
        <button type="button" onClick={kapat} title="Kenar çubuğunu kapat"
          className="rounded-md p-1.5 text-slate-400 transition hover:bg-slate-200/70 hover:text-slate-700
            dark:hover:bg-slate-800 dark:hover:text-slate-200">
          <PanelLeftClose className="size-4" />
        </button>
      </div>

      <div className="space-y-2 px-3 py-2">
        <button type="button" onClick={yeni}
          className="flex w-full items-center gap-2 rounded-xl bg-marka-600 px-3 py-2.5 text-sm font-medium text-white
            shadow-sm shadow-marka-900/20 transition hover:bg-marka-700">
          <Plus className="size-4" /> Yeni sohbet
        </button>
        <div className="relative">
          <Search className="pointer-events-none absolute left-2.5 top-1/2 size-3.5 -translate-y-1/2 text-slate-400" />
          <input value={arama} onChange={(e) => setArama(e.target.value)} placeholder="Sohbetlerde ara"
            className="w-full rounded-lg border border-slate-200 bg-white py-1.5 pl-8 pr-2 text-sm outline-none transition
              placeholder:text-slate-400 focus:border-marka-400 dark:border-slate-700 dark:bg-slate-900" />
        </div>
      </div>

      <nav className="flex-1 overflow-y-auto px-2 pb-3">
        {sohbetler.length === 0 && (
          <p className="px-3 py-6 text-center text-xs text-slate-400">Henüz sohbet yok. İlk sorunuzu sorun.</p>
        )}
        {gruplar.map(([ad, liste]) => (
          <div key={ad} className="mt-3">
            <div className="px-3 pb-1 text-[11px] font-medium uppercase tracking-wide text-slate-400">{ad}</div>
            {liste.map((s) => (
              <SohbetSatiri key={s.id} s={s} aktif={s.id === aktif} sec={() => sec(s.id)}
                adlandir={(b) => adlandir(s.id, b)} sil={() => sil(s.id)} />
            ))}
          </div>
        ))}
      </nav>

      <div className="flex items-center justify-between border-t border-slate-200 px-4 py-3 text-xs text-slate-500
        dark:border-slate-800 dark:text-slate-400">
        <span>Kaynak atıflı RAG · gpt-6.1-terra</span>
        <div className="flex items-center gap-0.5">
          <button type="button" onClick={temaDegistir} title={koyu ? 'Açık tema' : 'Koyu tema'}
            className="rounded-md p-1.5 transition hover:bg-slate-200/70 hover:text-slate-700 dark:hover:bg-slate-800
              dark:hover:text-slate-200">
            {koyu ? <Sun className="size-4" /> : <Moon className="size-4" />}
          </button>
          {cikis && (
            <button type="button" onClick={cikis} title="Çıkış yap" aria-label="Çıkış yap"
              className="rounded-md p-1.5 transition hover:bg-slate-200/70 hover:text-rose-600 dark:hover:bg-slate-800">
              <LogOut className="size-4" />
            </button>
          )}
        </div>
      </div>
    </aside>
  )
}

function SohbetSatiri({ s, aktif, sec, adlandir, sil }:
  { s: SohbetOzeti; aktif: boolean; sec: () => void; adlandir: (b: string) => void; sil: () => void }) {
  const [duzenle, setDuzenle] = useState(false)
  const [baslik, setBaslik] = useState(s.baslik)
  const [onay, setOnay] = useState(false)

  if (duzenle) {
    const bitir = () => { setDuzenle(false); if (baslik.trim() && baslik !== s.baslik) adlandir(baslik.trim()) }
    return (
      <div className="flex items-center gap-1 rounded-lg bg-white px-2 py-1 ring-1 ring-marka-400 dark:bg-slate-900">
        <input autoFocus value={baslik} maxLength={120} onChange={(e) => setBaslik(e.target.value)}
          onKeyDown={(e) => { if (e.key === 'Enter') bitir(); if (e.key === 'Escape') setDuzenle(false) }}
          onBlur={bitir} className="min-w-0 flex-1 bg-transparent py-1 text-sm outline-none" />
        <Check className="size-4 text-marka-600" />
      </div>
    )
  }
  return (
    <div className={`group relative flex items-center rounded-lg text-sm transition
      ${aktif ? 'bg-white text-slate-900 shadow-sm ring-1 ring-slate-200 dark:bg-slate-800 dark:text-white dark:ring-slate-700'
        : 'text-slate-600 hover:bg-slate-200/60 dark:text-slate-300 dark:hover:bg-slate-800/60'}`}>
      <button type="button" onClick={sec} className="flex min-w-0 flex-1 items-center gap-2 px-3 py-2 text-left">
        <MessageSquare className="size-3.5 shrink-0 opacity-50" />
        <span className="truncate">{s.baslik}</span>
      </button>
      <div className={`absolute right-1 flex items-center gap-0.5 rounded-md bg-inherit pl-1
        ${onay ? 'flex' : 'hidden group-hover:flex'}`}>
        {onay ? (
          <>
            <button type="button" title="Silmeyi onayla" onClick={sil}
              className="rounded p-1 text-rose-600 hover:bg-rose-50 dark:hover:bg-rose-950/40"><Check className="size-3.5" /></button>
            <button type="button" title="Vazgeç" onClick={() => setOnay(false)}
              className="rounded p-1 text-slate-400 hover:bg-slate-200 dark:hover:bg-slate-700"><X className="size-3.5" /></button>
          </>
        ) : (
          <>
            <button type="button" title="Yeniden adlandır" onClick={() => { setBaslik(s.baslik); setDuzenle(true) }}
              className="rounded p-1 text-slate-400 hover:bg-slate-200 hover:text-slate-700 dark:hover:bg-slate-700
                dark:hover:text-slate-200"><Pencil className="size-3.5" /></button>
            <button type="button" title="Sil" onClick={() => setOnay(true)}
              className="rounded p-1 text-slate-400 hover:bg-slate-200 hover:text-rose-600 dark:hover:bg-slate-700">
              <Trash2 className="size-3.5" /></button>
          </>
        )}
      </div>
    </div>
  )
}

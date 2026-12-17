import { Check, Copy, FoldVertical, Loader2, Scale, ThumbsDown, ThumbsUp, TriangleAlert } from 'lucide-react'
import { useEffect, useState } from 'react'
import { api, type Mesaj } from '../api'
import { KaynakListesi } from './KaynakListesi'
import { Markdown } from './Markdown'

export type Adim = { anahtar: string; metin: string; bitti: boolean; ek?: string }
export type EkranMesaji = Mesaj & { anahtar: string; canli?: boolean; adimlar?: Adim[]; baslangic?: number }

export function KullaniciMesaji({ m }: { m: EkranMesaji }) {
  return (
    <div className="belir flex justify-end">
      <div className="max-w-[85%] whitespace-pre-wrap rounded-2xl rounded-br-md bg-slate-100 px-4 py-2.5 leading-7
        text-slate-800 dark:bg-slate-800 dark:text-slate-100">{m.icerik}</div>
    </div>
  )
}

export function OzetAyraci({ m }: { m: EkranMesaji }) {
  const [acik, setAcik] = useState(false)
  return (
    <div className="belir my-2">
      <div className="flex items-center gap-3 text-xs text-slate-500 dark:text-slate-400">
        <div className="h-px flex-1 bg-slate-200 dark:bg-slate-800" />
        <button type="button" onClick={() => setAcik(!acik)}
          className="inline-flex items-center gap-1.5 rounded-full border border-slate-200 px-3 py-1 transition
            hover:border-marka-300 hover:text-marka-700 dark:border-slate-700 dark:hover:text-marka-300">
          <FoldVertical className="size-3.5" />
          Önceki mesajlar özetlendi · {acik ? 'gizle' : 'özeti göster'}
        </button>
        <div className="h-px flex-1 bg-slate-200 dark:bg-slate-800" />
      </div>
      {acik && (
        <div className="belir mx-auto mt-3 max-w-2xl rounded-xl border border-dashed border-slate-300 bg-slate-50 p-4
          text-sm dark:border-slate-700 dark:bg-slate-900/50">
          <Markdown metin={m.icerik} />
        </div>
      )}
    </div>
  )
}

function Adimlar({ adimlar, baslangic, yaziyor }: { adimlar: Adim[]; baslangic: number; yaziyor: boolean }) {
  const [, tik] = useState(0)
  useEffect(() => {
    if (yaziyor) return
    const t = setInterval(() => tik((x) => x + 1), 200)
    return () => clearInterval(t)
  }, [yaziyor])
  const gecen = ((Date.now() - baslangic) / 1000).toFixed(1)
  return (
    <ol className="mb-2 space-y-1.5 text-sm">
      {adimlar.map((a, i) => {
        const son = i === adimlar.length - 1
        const bekliyor = !a.bitti && !(yaziyor && son)
        return (
          <li key={a.anahtar + i} className="belir flex items-center gap-2 text-slate-500 dark:text-slate-400">
            {bekliyor
              ? <Loader2 className="size-3.5 shrink-0 animate-spin text-marka-600 dark:text-marka-400" />
              : <Check className="size-3.5 shrink-0 text-marka-600 dark:text-marka-400" />}
            <span className={bekliyor ? 'parilti font-medium' : ''}>{a.metin}</span>
            {a.ek && <span className="truncate rounded-md bg-slate-100 px-1.5 py-0.5 font-mono text-[11px] text-slate-600
              dark:bg-slate-800 dark:text-slate-300">{a.ek}</span>}
            {bekliyor && son && <span className="tabular-nums text-xs text-slate-400">{gecen} sn</span>}
          </li>
        )
      })}
    </ol>
  )
}

type AsistanProps = { m: EkranMesaji; kaynakAcik: boolean; kaynakAc: (a: boolean) => void }

export function AsistanMesaji({ m, kaynakAcik, kaynakAc }: AsistanProps) {
  const [vurgulu, setVurgulu] = useState<number | null>(null)
  const [kopyalandi, setKopyalandi] = useState(false)
  const [oy, setOy] = useState<number | null>(m.geri_bildirim ?? null)
  const yaziyor = !!m.icerik

  const kaynagaGit = (n: number) => {
    kaynakAc(true)
    setVurgulu(n)
    requestAnimationFrame(() =>
      document.getElementById(`${m.anahtar}-k${n}`)?.scrollIntoView({ behavior: 'smooth', block: 'nearest' }))
    setTimeout(() => setVurgulu(null), 1800)
  }

  const oyla = async (deger: 1 | -1) => {
    if (!m.sorgu_id || oy === deger) return
    setOy(deger)
    try { await api.geriBildirim(m.sorgu_id, deger) } catch { setOy(null) }
  }

  return (
    <div className="belir flex gap-3">
      <div className="mt-0.5 flex size-7 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br
        from-marka-500 to-marka-700 text-white shadow-sm shadow-marka-900/20">
        <Scale className="size-4" />
      </div>
      <div className="min-w-0 flex-1">
        {m.canli && m.adimlar && (
          <Adimlar adimlar={m.adimlar} baslangic={m.baslangic ?? Date.now()} yaziyor={yaziyor} />
        )}
        {!m.canli && m.arama_sorgusu && (
          <div className="mb-1.5 flex items-center gap-1.5 text-xs text-slate-400">
            <Check className="size-3" /> Mevzuatta arandı
            <span className="truncate font-mono text-[11px]">“{m.arama_sorgusu}”</span>
          </div>
        )}
        {m.canli && m.kaynaklar.length > 0 && !yaziyor && (
          <KaynakListesi kaynaklar={m.kaynaklar} mesajAnahtari={m.anahtar} vurgulu={vurgulu} acik={kaynakAcik} ac={kaynakAc} />
        )}
        {yaziyor && <Markdown metin={m.icerik} akiyor={m.canli} kaynagaGit={kaynagaGit} />}
        {m.durum === 'durduruldu' && <p className="mt-1 text-xs italic text-slate-400">Durduruldu.</p>}
        {m.durum === 'hata' && (
          <p className="mt-1 flex items-center gap-1.5 text-sm text-rose-600 dark:text-rose-400">
            <TriangleAlert className="size-4" /> Cevap alınamadı. Lütfen tekrar deneyin.
          </p>
        )}
        {yaziyor && (
          <KaynakListesi kaynaklar={m.kaynaklar} mesajAnahtari={m.anahtar} vurgulu={vurgulu} acik={kaynakAcik} ac={kaynakAc} />
        )}
        {!m.canli && m.icerik && (
          <div className="mt-2 flex items-center gap-0.5 text-slate-400">
            <IkonDugme baslik={kopyalandi ? 'Kopyalandı' : 'Kopyala'} onClick={async () => {
              await navigator.clipboard.writeText(m.icerik)
              setKopyalandi(true)
              setTimeout(() => setKopyalandi(false), 1500)
            }}>{kopyalandi ? <Check className="size-4" /> : <Copy className="size-4" />}</IkonDugme>
            {m.sorgu_id && <>
              <IkonDugme baslik="Faydalı" secili={oy === 1} onClick={() => oyla(1)}><ThumbsUp className="size-4" /></IkonDugme>
              <IkonDugme baslik="Faydalı değil" secili={oy === -1} onClick={() => oyla(-1)}><ThumbsDown className="size-4" /></IkonDugme>
            </>}
            {m.sure_ms ? <span className="ml-2 text-xs tabular-nums">{(m.sure_ms / 1000).toFixed(1)} sn</span> : null}
          </div>
        )}
      </div>
    </div>
  )
}

function IkonDugme({ baslik, onClick, secili, children }:
  { baslik: string; onClick: () => void; secili?: boolean; children: React.ReactNode }) {
  return (
    <button type="button" title={baslik} aria-label={baslik} onClick={onClick}
      className={`rounded-md p-1.5 transition hover:bg-slate-100 hover:text-slate-700 dark:hover:bg-slate-800
        dark:hover:text-slate-200 ${secili ? 'text-marka-600 dark:text-marka-400' : ''}`}>
      {children}
    </button>
  )
}

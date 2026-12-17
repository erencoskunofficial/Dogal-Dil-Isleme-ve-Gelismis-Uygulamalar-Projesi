import { ArrowDown, Menu, Plus } from 'lucide-react'
import { useCallback, useEffect, useRef, useState } from 'react'
import { api, mesajGonder, type Baglam, type Mesaj, type Olay, type SohbetOzeti } from './api'
import { BaglamGostergesi } from './components/BaglamGostergesi'
import { BosEkran } from './components/BosEkran'
import { KenarCubugu } from './components/KenarCubugu'
import { AsistanMesaji, KullaniciMesaji, OzetAyraci, type EkranMesaji } from './components/Mesaj'
import { Yazici } from './components/Yazici'

const yoldanId = () => location.pathname.match(/^\/s\/([0-9a-f]{32})$/)?.[1] ?? null
const ekrana = (m: Mesaj): EkranMesaji => ({ ...m, anahtar: `m${m.id}` })
const genisEkran = () => matchMedia('(min-width: 1024px)').matches

export default function App({ cikis }: { cikis?: () => void }) {
  const [sohbetler, setSohbetler] = useState<SohbetOzeti[]>([])
  const [aktif, setAktif] = useState<string | null>(yoldanId)
  const [mesajlar, setMesajlar] = useState<EkranMesaji[]>([])
  const [baglam, setBaglam] = useState<Baglam | null>(null)
  const [girdi, setGirdi] = useState('')
  const [akiyor, setAkiyor] = useState(false)
  const [yukleniyor, setYukleniyor] = useState(false)
  const [hata, setHata] = useState<string | null>(null)
  const [kenar, setKenar] = useState(genisEkran)
  const [koyu, setKoyu] = useState(() => document.documentElement.classList.contains('dark'))
  const [kaynakAcik, setKaynakAcik] = useState<Record<string, boolean>>({})
  const [altta, setAltta] = useState(true)
  const [odak, setOdak] = useState(0)

  const iptal = useRef<AbortController | null>(null)
  const aktifRef = useRef(aktif)
  aktifRef.current = aktif
  const kaydirma = useRef<HTMLDivElement>(null)

  const listeyiYenile = useCallback(() => api.sohbetler().then(setSohbetler).catch(() => {}), [])
  useEffect(() => { listeyiYenile() }, [listeyiYenile])

  // Adres çubuğu ↔ aktif sohbet
  useEffect(() => {
    const geri = () => setAktif(yoldanId())
    addEventListener('popstate', geri)
    return () => removeEventListener('popstate', geri)
  }, [])
  const git = (id: string | null) => {
    history.pushState(null, '', id ? `/s/${id}` : '/')
    setAktif(id)
  }

  // Aktif sohbet değişince mesajları yükle (akış sırasında oluşturulan sohbet zaten ekranda)
  const akistaOlusan = useRef<string | null>(null)
  useEffect(() => {
    setHata(null)
    if (!aktif) { setMesajlar([]); setBaglam(null); return }
    if (akistaOlusan.current === aktif) return
    setYukleniyor(true)
    api.sohbet(aktif)
      .then((d) => { setMesajlar(d.mesajlar.map(ekrana)); setBaglam(d.baglam); setKaynakAcik({}) })
      .catch(() => { setHata('Sohbet bulunamadı.'); setMesajlar([]) })
      .finally(() => setYukleniyor(false))
  }, [aktif])

  useEffect(() => {
    document.documentElement.classList.toggle('dark', koyu)
    localStorage.setItem('tema', koyu ? 'koyu' : 'acik')
  }, [koyu])

  // Akış sırasında kullanıcı aşağıdaysa en alta yapışık kal
  useEffect(() => {
    if (altta) kaydirma.current?.scrollTo({ top: kaydirma.current.scrollHeight })
  }, [mesajlar, altta])

  const canliyiGuncelle = (f: (m: EkranMesaji) => EkranMesaji) =>
    setMesajlar((liste) => liste.map((m) => (m.canli ? f(m) : m)))

  const olayda = (o: Olay) => {
    switch (o.tur) {
      case 'durum':
        canliyiGuncelle((m) => {
          const adimlar = (m.adimlar ?? []).map((a) => ({ ...a, bitti: true }))
          return { ...m, adimlar: [...adimlar, { anahtar: o.adim, metin: o.metin, bitti: false }] }
        })
        break
      case 'arama':
        canliyiGuncelle((m) => ({
          ...m, arama_sorgusu: o.sorgu,
          adimlar: (m.adimlar ?? []).map((a) => (a.anahtar === 'arama' ? { ...a, ek: o.sorgu } : a)),
        }))
        break
      case 'kaynaklar':
        canliyiGuncelle((m) => ({
          ...m, kaynaklar: o.kaynaklar,
          adimlar: (m.adimlar ?? []).map((a) =>
            a.anahtar === 'arama' ? { ...a, bitti: true, metin: `${o.kaynaklar.length} ilgili madde bulundu` } : a),
        }))
        break
      case 'sikistirma':
        setBaglam(o.baglam)
        setMesajlar((liste) => {
          const i = liste.findLastIndex((m) => m.rol === 'user')
          const ozet: EkranMesaji = { anahtar: `ozet-${Date.now()}`, rol: 'ozet', icerik: o.ozet, kaynaklar: [] }
          return i < 0 ? [...liste, ozet] : [...liste.slice(0, i), ozet, ...liste.slice(i)]
        })
        break
      case 'parca':
        canliyiGuncelle((m) => ({
          ...m, icerik: m.icerik + o.metin,
          adimlar: m.icerik ? m.adimlar : (m.adimlar ?? []).map((a) => ({ ...a, bitti: true })),
        }))
        break
      case 'bitti':
        canliyiGuncelle((m) => ({ ...m, id: o.mesaj_id, sorgu_id: o.sorgu_id, sure_ms: o.sure_ms, durum: 'tamam', canli: false }))
        setBaglam(o.baglam)
        setSohbetler((l) => l.map((s) => (s.id === akistaOlusan.current || s.id === aktifRef.current ? { ...s, baslik: o.baslik } : s)))
        listeyiYenile()
        break
      case 'hata':
        canliyiGuncelle((m) => ({ ...m, durum: 'hata', canli: false }))
        break
    }
  }

  const gonder = async (metin = girdi) => {
    metin = metin.trim()
    if (!metin || akiyor) return
    setHata(null)
    setGirdi('')
    setAltta(true)
    setAkiyor(true)
    const kontrol = new AbortController()
    iptal.current = kontrol
    let id = aktif
    // Mesaj sunucu cevabı beklenmeden hemen ekrana gelir
    const zaman = Date.now()
    setMesajlar((liste) => [
      ...liste,
      { anahtar: `k${zaman}`, rol: 'user', icerik: metin, kaynaklar: [] },
      { anahtar: `a${zaman}`, rol: 'assistant', icerik: '', kaynaklar: [], canli: true, adimlar: [], baslangic: zaman },
    ])
    try {
      if (!id) {
        const s = await api.olustur()
        id = s.id
        akistaOlusan.current = id
        setBaglam(s.baglam)
        git(id)
        setSohbetler((l) => [{ ...s, mesaj_sayisi: 0 }, ...l])
      }
      await mesajGonder(id, metin, olayda, kontrol.signal)
      // akış "bitti" olmadan kapandıysa (ağ kesintisi) mesajı hata olarak işaretle
      canliyiGuncelle((m) => ({ ...m, durum: 'hata', canli: false }))
    } catch (e) {
      if ((e as Error).name === 'AbortError') {
        canliyiGuncelle((m) => ({ ...m, durum: 'durduruldu', canli: false }))
        // sunucu yarım cevabı kaydeder; kimlikler için yeniden yükle
        if (id) setTimeout(() => api.sohbet(id!).then((d) => { setMesajlar(d.mesajlar.map(ekrana)); setBaglam(d.baglam) }), 600)
      } else {
        canliyiGuncelle((m) => ({ ...m, durum: 'hata', canli: false }))
        setHata((e as Error).message)
      }
    } finally {
      setAkiyor(false)
      iptal.current = null
      akistaOlusan.current = null
      listeyiYenile()
      setOdak((x) => x + 1)
    }
  }

  const yeni = () => {
    if (akiyor) iptal.current?.abort()
    git(null)
    setGirdi('')
    setOdak((x) => x + 1)
    if (!genisEkran()) setKenar(false)
  }

  const sec = (id: string) => {
    if (akiyor) iptal.current?.abort()
    git(id)
    if (!genisEkran()) setKenar(false)
  }

  const sil = async (id: string) => {
    await api.sil(id).catch(() => {})
    if (id === aktif) git(null)
    listeyiYenile()
  }

  const adlandir = async (id: string, baslik: string) => {
    await api.adlandir(id, baslik).catch(() => {})
    listeyiYenile()
  }

  const sikistir = async () => {
    if (!aktif) return
    await api.sikistir(aktif)
    const d = await api.sohbet(aktif)
    setMesajlar(d.mesajlar.map(ekrana))
    setBaglam(d.baglam)
  }

  const baslik = sohbetler.find((s) => s.id === aktif)?.baslik ?? 'Yeni sohbet'
  const bos = !aktif && mesajlar.length === 0

  return (
    <div className="flex h-full overflow-hidden">
      {/* Kenar çubuğu: geniş ekranda sütun, dar ekranda üst katman */}
      {kenar && (
        <>
          <div className="fixed inset-0 z-30 bg-slate-950/40 backdrop-blur-sm lg:hidden" onClick={() => setKenar(false)} />
          <div className="fixed inset-y-0 left-0 z-40 lg:static lg:z-auto">
            <KenarCubugu sohbetler={sohbetler} aktif={aktif} yeni={yeni} sec={sec} adlandir={adlandir} sil={sil}
              kapat={() => setKenar(false)} koyu={koyu} temaDegistir={() => setKoyu(!koyu)} cikis={cikis} />
          </div>
        </>
      )}

      <main className="relative flex min-w-0 flex-1 flex-col">
        <header className="flex h-14 shrink-0 items-center gap-2 border-b border-slate-200/70 px-3 dark:border-slate-800/70">
          {!kenar && (
            <>
              <button type="button" onClick={() => setKenar(true)} title="Sohbetler"
                className="rounded-lg p-2 text-slate-500 transition hover:bg-slate-100 dark:hover:bg-slate-800">
                <Menu className="size-5" />
              </button>
              <button type="button" onClick={yeni} title="Yeni sohbet"
                className="rounded-lg p-2 text-slate-500 transition hover:bg-slate-100 dark:hover:bg-slate-800">
                <Plus className="size-5" />
              </button>
            </>
          )}
          <h2 className="min-w-0 flex-1 truncate px-1 text-sm font-medium text-slate-700 dark:text-slate-200">{baslik}</h2>
          {aktif && <BaglamGostergesi baglam={baglam} sikistir={sikistir} mesgul={akiyor} />}
        </header>

        <div ref={kaydirma} className="flex-1 overflow-y-auto"
          onScroll={(e) => {
            const t = e.currentTarget
            setAltta(t.scrollHeight - t.scrollTop - t.clientHeight < 80)
          }}>
          {bos ? (
            <div className="flex min-h-full items-center py-10"><BosEkran sec={(s) => gonder(s)} /></div>
          ) : (
            <div className="mx-auto w-full max-w-3xl space-y-7 px-4 pb-10 pt-6">
              {yukleniyor && <div className="h-24 animate-pulse rounded-xl bg-slate-100 dark:bg-slate-800/50" />}
              {mesajlar.map((m) =>
                m.rol === 'user' ? <KullaniciMesaji key={m.anahtar} m={m} />
                  : m.rol === 'ozet' ? <OzetAyraci key={m.anahtar} m={m} />
                    : <AsistanMesaji key={m.anahtar} m={m} kaynakAcik={!!kaynakAcik[m.anahtar]}
                      kaynakAc={(a) => setKaynakAcik((k) => ({ ...k, [m.anahtar]: a }))} />)}
              {hata && <p className="text-center text-sm text-rose-600 dark:text-rose-400">{hata}</p>}
            </div>
          )}
        </div>

        {!altta && !bos && (
          <button type="button" onClick={() => { setAltta(true) }} title="En alta in"
            className="absolute bottom-36 left-1/2 -translate-x-1/2 rounded-full border border-slate-200 bg-white p-2
              text-slate-500 shadow-md transition hover:text-slate-800 dark:border-slate-700 dark:bg-slate-900">
            <ArrowDown className="size-4" />
          </button>
        )}

        <div className="mx-auto w-full max-w-3xl px-4 pb-4">
          <Yazici deger={girdi} degistir={setGirdi} gonder={() => gonder()} durdur={() => iptal.current?.abort()}
            akiyor={akiyor} odak={odak} />
          <p className="mt-2 text-center text-[11px] text-slate-400">
            Cevaplar yalnızca korpustaki 13 mevzuat belgesine dayanır; hukuki danışmanlık yerine geçmez.
          </p>
        </div>
      </main>
    </div>
  )
}

// FastAPI uç noktaları ve sohbet akışı (Server-Sent Events, POST ile).

export type Kaynak = {
  sira: number
  chunk_id: string
  belge_id: string
  belge_ad: string
  belge_kisa_ad: string | null
  kaynak_url: string | null
  madde_no: string | null
  fikra_no: string | null
  baslik: string | null
  sayfa_baslangic: number | null
  sayfa_bitis: number | null
  skor: number | null
  metin: string
}

export type Baglam = { kullanilan: number; pencere: number; oran: number; esik: number }

export type SohbetOzeti = {
  id: string
  baslik: string
  olusturma: string
  guncelleme: string
  baglam_token: number
  mesaj_sayisi: number
}

export type Mesaj = {
  id?: number
  rol: 'user' | 'assistant' | 'ozet'
  icerik: string
  zaman?: string
  arama_sorgusu?: string | null
  kaynaklar: Kaynak[]
  sorgu_id?: number | null
  sure_ms?: number | null
  durum?: 'tamam' | 'durduruldu' | 'hata'
  geri_bildirim?: number | null
}

export type SohbetDetayi = SohbetOzeti & { ozet: string | null; mesajlar: Mesaj[]; baglam: Baglam }

export type Olay =
  | { tur: 'durum'; adim: 'anlama' | 'arama' | 'sikistirma' | 'dusunme'; metin: string }
  | { tur: 'arama'; sorgu: string }
  | { tur: 'kaynaklar'; kaynaklar: Kaynak[] }
  | { tur: 'sikistirma'; ozet: string; ozetlenen_mesaj: number; baglam: Baglam }
  | { tur: 'parca'; metin: string }
  | { tur: 'bitti'; mesaj_id: number; sorgu_id: number; baslik: string; baglam: Baglam; sure_ms: number }
  | { tur: 'hata'; metin: string }

export type Oturum = { giris_gerekli: boolean; girildi: boolean; kullanici: string | null }

async function json<T>(r: Response): Promise<T> {
  // Oturum düştüyse (süre doldu, çıkış yapıldı) uygulama giriş ekranına döner
  if (r.status === 401 && !r.url.endsWith('/api/giris')) dispatchEvent(new Event('oturum-dustu'))
  if (!r.ok) {
    let mesaj = `İstek başarısız (${r.status})`
    try {
      const d = await r.json()
      if (typeof d?.detail === 'string') mesaj = d.detail
    } catch { /* gövde JSON değil */ }
    throw new Error(mesaj)
  }
  return r.status === 204 ? (undefined as T) : r.json()
}

const postJson = (yol: string, govde: unknown) =>
  fetch(yol, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(govde) })

export const api = {
  oturum: () => fetch('/api/oturum').then(json<Oturum>),
  giris: (kullanici: string, sifre: string) => postJson('/api/giris', { kullanici, sifre }).then(json<{ girildi: boolean }>),
  cikis: () => fetch('/api/cikis', { method: 'POST' }).then(json<{ girildi: boolean }>),
  sohbetler: () => fetch('/api/sohbetler').then(json<SohbetOzeti[]>),
  sohbet: (id: string) => fetch(`/api/sohbetler/${id}`).then(json<SohbetDetayi>),
  olustur: () => fetch('/api/sohbetler', { method: 'POST' }).then(json<SohbetOzeti & { baglam: Baglam }>),
  adlandir: (id: string, baslik: string) =>
    fetch(`/api/sohbetler/${id}`, {
      method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ baslik }),
    }).then(json<SohbetOzeti>),
  sil: (id: string) => fetch(`/api/sohbetler/${id}`, { method: 'DELETE' }).then(json<void>),
  sikistir: (id: string) =>
    fetch(`/api/sohbetler/${id}/sikistir`, { method: 'POST' })
      .then(json<{ ozet: string; ozetlenen_mesaj: number; baglam: Baglam }>),
  geriBildirim: (sorgu_id: number, deger: 1 | -1) =>
    fetch('/api/geri-bildirim', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ sorgu_id, deger }),
    }).then(json<{ id: number }>),
}

/** Mesajı gönderir, sunucudan gelen olayları sırayla `olayda`ya iletir. */
export async function mesajGonder(id: string, icerik: string, olayda: (o: Olay) => void, sinyal: AbortSignal) {
  const r = await fetch(`/api/sohbetler/${id}/mesaj`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Accept: 'text/event-stream' },
    body: JSON.stringify({ icerik }),
    signal: sinyal,
  })
  if (!r.ok || !r.body) await json(r)
  const okuyucu = r.body!.pipeThrough(new TextDecoderStream()).getReader()
  let tampon = ''
  for (;;) {
    const { value, done } = await okuyucu.read()
    if (done) break
    tampon += value
    let ayrac: number
    while ((ayrac = tampon.indexOf('\n\n')) >= 0) {
      const blok = tampon.slice(0, ayrac)
      tampon = tampon.slice(ayrac + 2)
      for (const satir of blok.split('\n')) if (satir.startsWith('data: ')) olayda(JSON.parse(satir.slice(6)))
    }
  }
}

import type { Kaynak, SohbetOzeti } from './api'

export const tokenYaz = (n: number) => (n >= 1000 ? `${(n / 1000).toFixed(n >= 10_000 ? 0 : 1)}k` : `${n}`)

export function kaynakYeri(k: Kaynak) {
  const madde = k.madde_no ? `md. ${k.madde_no}${k.fikra_no ? `/${k.fikra_no}` : ''}` : ''
  const sayfa = k.sayfa_baslangic
    ? `s. ${k.sayfa_baslangic}${k.sayfa_bitis && k.sayfa_bitis !== k.sayfa_baslangic ? `–${k.sayfa_bitis}` : ''}`
    : ''
  return [madde, sayfa].filter(Boolean).join(' · ')
}

export function resmiBaglanti(k: Kaynak) {
  if (!k.kaynak_url) return null
  return k.kaynak_url.toLowerCase().includes('.pdf') && k.sayfa_baslangic
    ? `${k.kaynak_url}#page=${k.sayfa_baslangic}`
    : k.kaynak_url
}

const GUN = 86_400_000

/** Kenar çubuğu için tarih grupları: Bugün, Dün, Son 7 gün, Son 30 gün, Daha eski. */
export function grupla(sohbetler: SohbetOzeti[]) {
  const bugun = new Date()
  bugun.setHours(0, 0, 0, 0)
  const sinirlar: [string, number][] = [
    ['Bugün', bugun.getTime()],
    ['Dün', bugun.getTime() - GUN],
    ['Son 7 gün', bugun.getTime() - 7 * GUN],
    ['Son 30 gün', bugun.getTime() - 30 * GUN],
    ['Daha eski', -Infinity],
  ]
  const gruplar = new Map<string, SohbetOzeti[]>()
  for (const s of sohbetler) {
    const t = new Date(s.guncelleme).getTime()
    const ad = sinirlar.find(([, sinir]) => t >= sinir)![0]
    gruplar.set(ad, [...(gruplar.get(ad) ?? []), s])
  }
  return [...gruplar.entries()]
}

/** "[Kaynak 1]", "[Kaynak 1, Kaynak 3]", "[Kaynak 2; 4]" → tıklanabilir markdown bağlantıları. */
export function atiflariBagla(metin: string) {
  return metin.replace(/\[((?:\s*(?:Kaynak\s*)?\d+\s*[,;ve]*\s*)+)\]/gi, (tum, ic: string) => {
    if (!/kaynak/i.test(ic)) return tum
    const numaralar = [...ic.matchAll(/\d+/g)].map((m) => m[0])
    return numaralar.map((n) => `[${n}](#kaynak-${n})`).join('')
  })
}

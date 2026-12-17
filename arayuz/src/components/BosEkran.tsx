import { CreditCard, Landmark, Scale, ShieldCheck, Wallet } from 'lucide-react'

const ORNEKLER = [
  { ikon: CreditCard, metin: 'Kredi kartı asgari ödememi üç ay ödemezsem ne olur?' },
  { ikon: Wallet, metin: 'Banka hesap işletim ücreti alabilir mi?' },
  { ikon: ShieldCheck, metin: 'Bankam bilgilerimi pazarlama şirketiyle paylaşabilir mi?' },
  { ikon: Landmark, metin: 'Yıllardır kullanmadığım hesaptaki paraya ne olur?' },
]

export function BosEkran({ sec }: { sec: (s: string) => void }) {
  return (
    <div className="belir mx-auto flex max-w-2xl flex-col items-center px-4 text-center">
      <div className="flex size-14 items-center justify-center rounded-2xl bg-gradient-to-br from-marka-400 to-marka-700
        text-white shadow-lg shadow-marka-900/20"><Scale className="size-7" /></div>
      <h1 className="mt-5 text-2xl font-semibold tracking-tight text-slate-900 sm:text-3xl dark:text-white">
        Bankacılık mevzuatına sorun
      </h1>
      <p className="mt-2 max-w-md text-sm leading-6 text-slate-500 dark:text-slate-400">
        Cevaplar 13 resmî belgeye (5411, 5464, KVKK, BDDK ve TCMB düzenlemeleri) dayanır ve her bilginin kaynağı
        madde, fıkra ve sayfa numarasıyla gösterilir.
      </p>
      <div className="mt-8 grid w-full gap-2 sm:grid-cols-2">
        {ORNEKLER.map(({ ikon: Ikon, metin }) => (
          <button key={metin} type="button" onClick={() => sec(metin)}
            className="group flex items-start gap-3 rounded-xl border border-slate-200 bg-white p-3.5 text-left text-sm
              text-slate-600 transition hover:-translate-y-0.5 hover:border-marka-300 hover:shadow-md
              dark:border-slate-800 dark:bg-slate-900/60 dark:text-slate-300 dark:hover:border-marka-700">
            <Ikon className="mt-0.5 size-4 shrink-0 text-marka-600 dark:text-marka-400" />
            <span>{metin}</span>
          </button>
        ))}
      </div>
    </div>
  )
}

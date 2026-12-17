import { ArrowUp, Square } from 'lucide-react'
import { useEffect, useRef } from 'react'

const MAKS = 1000

type Props = { deger: string; degistir: (s: string) => void; gonder: () => void; durdur: () => void; akiyor: boolean; odak?: number }

export function Yazici({ deger, degistir, gonder, durdur, akiyor, odak }: Props) {
  const alan = useRef<HTMLTextAreaElement>(null)

  useEffect(() => {
    const t = alan.current
    if (!t) return
    t.style.height = 'auto'
    t.style.height = `${Math.min(t.scrollHeight, 220)}px`
  }, [deger])

  useEffect(() => { alan.current?.focus() }, [odak])

  const bos = !deger.trim()
  return (
    <form
      onSubmit={(e) => { e.preventDefault(); if (!akiyor && !bos) gonder() }}
      className="relative rounded-2xl border border-slate-200 bg-white shadow-lg shadow-slate-900/5 transition
        focus-within:border-marka-400 focus-within:ring-4 focus-within:ring-marka-400/15
        dark:border-slate-700 dark:bg-slate-900 dark:shadow-black/30"
    >
      <label htmlFor="mesaj" className="sr-only">Mesajınız</label>
      <textarea
        id="mesaj"
        ref={alan}
        rows={1}
        value={deger}
        maxLength={MAKS}
        onChange={(e) => degistir(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === 'Enter' && !e.shiftKey && !e.nativeEvent.isComposing) {
            e.preventDefault()
            if (!akiyor && !bos) gonder()
          }
        }}
        placeholder="Bankacılık mevzuatıyla ilgili sorunuzu yazın…"
        className="block max-h-56 w-full resize-none bg-transparent px-4 pb-12 pt-3.5 leading-6 text-slate-800
          outline-none placeholder:text-slate-400 dark:text-slate-100"
      />
      <div className="absolute inset-x-3 bottom-2.5 flex items-center justify-between">
        <span className="text-[11px] text-slate-400">
          {deger.length > MAKS * 0.8 ? `${deger.length} / ${MAKS}` : 'Enter gönderir · Shift+Enter yeni satır'}
        </span>
        {akiyor ? (
          <button type="button" onClick={durdur} title="Durdur" aria-label="Durdur"
            className="flex size-8 items-center justify-center rounded-lg bg-slate-800 text-white transition
              hover:bg-slate-700 dark:bg-slate-100 dark:text-slate-900 dark:hover:bg-white">
            <Square className="size-3.5 fill-current" />
          </button>
        ) : (
          <button type="submit" disabled={bos} title="Gönder" aria-label="Gönder"
            className="flex size-8 items-center justify-center rounded-lg bg-marka-600 text-white transition
              hover:bg-marka-700 disabled:cursor-not-allowed disabled:bg-slate-200 disabled:text-slate-400
              dark:disabled:bg-slate-800 dark:disabled:text-slate-600">
            <ArrowUp className="size-4" />
          </button>
        )}
      </div>
    </form>
  )
}

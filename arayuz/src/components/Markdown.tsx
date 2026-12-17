import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { atiflariBagla } from '../yardimci'

type Props = { metin: string; akiyor?: boolean; kaynagaGit?: (n: number) => void }

/** Asistan cevabı: markdown + [Kaynak N] atıfları tıklanabilir rozet olarak. */
export function Markdown({ metin, akiyor, kaynagaGit }: Props) {
  return (
    <div className={`prose prose-slate max-w-none dark:prose-invert prose-p:leading-7 prose-li:my-0.5
      prose-headings:font-semibold prose-a:text-marka-700 dark:prose-a:text-marka-400 ${akiyor ? 'imlec' : ''}`}>
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          a({ href, children }) {
            const m = href?.match(/^#kaynak-(\d+)$/)
            if (m) {
              const n = Number(m[1])
              return (
                <button
                  type="button"
                  onClick={() => kaynagaGit?.(n)}
                  title={`Kaynak ${n}'e git`}
                  className="mx-0.5 inline-flex h-5 min-w-5 -translate-y-px items-center justify-center rounded-md
                    bg-marka-100 px-1 align-middle text-[11px] font-semibold text-marka-800 no-underline
                    transition hover:bg-marka-600 hover:text-white dark:bg-marka-900/60 dark:text-marka-200
                    dark:hover:bg-marka-500 dark:hover:text-slate-950"
                >
                  {n}
                </button>
              )
            }
            return <a href={href} target="_blank" rel="noreferrer">{children}</a>
          },
        }}
      >
        {atiflariBagla(metin)}
      </ReactMarkdown>
    </div>
  )
}

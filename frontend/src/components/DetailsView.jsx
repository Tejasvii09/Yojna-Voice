import { useState } from 'react'
import Icon from './Icon'
import { rupees } from '../lib/format'

export default function DetailsView({ t, lang, scheme, onBack, onListen }) {
  const [done, setDone] = useState({})
  const loc = scheme.i18n?.[lang] || {}
  const docs = loc.documents?.length === (scheme.documents || []).length ? loc.documents : scheme.documents || []
  const ready = docs.filter((_, i) => done[i]).length

  return (
    <div className="flex w-full flex-col gap-4 pb-28">
      <button onClick={onBack} className="flex h-11 w-fit items-center gap-1 text-lg font-bold text-navy">
        <Icon name="arrow_back" /> {t.back}
      </button>

      <section className="rounded-2xl bg-wash p-4">
        <h2 className="text-3xl font-extrabold leading-snug text-navy-deep">{loc.name || scheme.name}</h2>
        <div className="mt-3 grid grid-cols-2 gap-3">
          <div className="rounded-xl bg-white p-3 shadow-sm">
            <p className="text-sm font-semibold text-slate-500">{t.benefit}</p>
            <p className="text-base font-bold text-amber-ink">{loc.benefit || scheme.benefit}</p>
          </div>
          <div className="rounded-xl bg-white p-3 shadow-sm">
            <p className="text-sm font-semibold text-slate-500">{t.lastDate}</p>
            <p className="text-base font-bold text-amber-ink">{scheme.lastDate || t.dateUnknown}</p>
          </div>
        </div>
        {scheme.incomeLimit && (
          <p className="mt-3 text-base text-slate-700">{t.income}: &lt; {rupees(scheme.incomeLimit)}</p>
        )}
        <p className="mt-1 text-base text-slate-700"><b>{t.department}:</b> {loc.department || scheme.department}</p>
      </section>

      {(loc.note || scheme.note) && (
        <p className="rounded-lg border border-amber-ink/30 bg-amber-soft p-3 text-base text-ink">
          ℹ️ {loc.note || scheme.note}
        </p>
      )}
      <button onClick={onListen} className="flex h-12 items-center justify-center gap-2 rounded-lg bg-wash text-lg font-bold text-navy">
        <Icon name="volume_up" /> {t.listen}
      </button>

      <section>
        <h3 className="mb-2 text-xl font-bold">{t.documents}</h3>
        <div className="flex flex-col gap-2">
          {docs.map((d, i) => (
            <label key={i} className="flex min-h-14 cursor-pointer items-center gap-3 rounded-xl border border-line bg-white p-3 text-lg">
              <input
                type="checkbox"
                checked={!!done[i]}
                onChange={(e) => setDone({ ...done, [i]: e.target.checked })}
                className="h-6 w-6 accent-navy"
              />
              <span className="flex-1">{d}</span>
            </label>
          ))}
        </div>
        <p className="mt-2 text-base font-semibold text-navy">{t.checklist}: {ready}/{docs.length}</p>
      </section>

      <p className="text-center text-sm text-slate-600">{t.verify}</p>

      <div className="fixed inset-x-0 bottom-0 border-t border-line bg-white p-3">
        <a
          href={scheme.applyUrl}
          target="_blank"
          rel="noreferrer"
          className="mx-auto flex h-14 max-w-md items-center justify-center gap-2 rounded-xl bg-navy text-lg font-bold text-white"
        >
          {t.applyNow} <Icon name="open_in_new" />
        </a>
      </div>
    </div>
  )
}

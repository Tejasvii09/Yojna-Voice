import Icon from './Icon'
import { levelLabel, rupees } from '../lib/format'

export default function SchemeCard({ t, lang, scheme, onListen, onOpen }) {
  const loc = scheme.i18n?.[lang] || {}
  const name = loc.name || scheme.name
  const benefit = loc.benefit || scheme.benefit
  const needsCheck = scheme.needsCheck?.length > 0

  const chips = []
  if (scheme.minLevel && scheme.maxLevel) {
    const a = levelLabel(scheme.minLevel, t, lang)
    const b = levelLabel(scheme.maxLevel, t, lang)
    if (a && b) chips.push(['school', a === b ? a : `${a} – ${b}`])
  }
  if (scheme.incomeLimit) chips.push(['payments', '< ' + rupees(scheme.incomeLimit)])
  if (loc.department || scheme.department) chips.push(['account_balance', loc.department || scheme.department])

  return (
    <article className="w-full rounded-2xl border-[1.5px] border-line bg-white p-4 shadow-sm">
      <span className={`inline-flex items-center gap-1 rounded-full px-3 py-1 text-sm font-bold ${needsCheck ? 'bg-amber-soft text-amber-ink' : 'bg-emerald-soft text-emerald-ink'}`}>
        <Icon name={needsCheck ? 'help' : 'check_circle'} fill /> {needsCheck ? t.checkDetails : t.eligible}
      </span>
      <h3 className="mt-3 text-2xl font-extrabold leading-snug text-ink">{name}</h3>
      <div className="mt-3 rounded-xl bg-amber-soft p-3">
        <p className="text-sm font-bold text-amber-ink">{t.benefit}</p>
        <p className="text-lg font-semibold text-ink">{benefit}</p>
      </div>
      <div className="mt-3 flex flex-wrap gap-2">
        {chips.map(([icon, text]) => (
          <span key={icon + text} className="inline-flex items-center gap-1 rounded-lg border border-line bg-canvas px-3 py-1 text-base">
            <Icon name={icon} className="text-lg! text-navy" /> {text}
          </span>
        ))}
      </div>
      {(loc.note || scheme.note) && (
        <p className="mt-3 rounded-lg border border-amber-ink/30 bg-amber-soft p-3 text-base text-ink">
          ℹ️ {loc.note || scheme.note}
        </p>
      )}
      <button onClick={onListen} className="mt-3 flex h-12 w-full items-center justify-center gap-2 rounded-lg bg-wash text-lg font-bold text-navy">
        <Icon name="volume_up" /> {t.listen}
      </button>
      <button onClick={onOpen} className="mt-2 flex h-14 w-full items-center justify-center gap-2 rounded-xl bg-navy text-lg font-bold text-white">
        {t.detailsApply} <Icon name="arrow_forward" />
      </button>
    </article>
  )
}

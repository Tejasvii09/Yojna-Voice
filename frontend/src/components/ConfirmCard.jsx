import { useState } from 'react'
import Icon from './Icon'
import { levelLabel, rupees } from '../lib/format'

const LEVELS = [8, 9, 10, 11, 12, 13, 14, 15]
const CATEGORIES = ['General', 'OBC', 'SC', 'ST', 'EWS', 'SEBC', 'Other']

export default function ConfirmCard({ t, lang, profile, transcript, onChange, onYes, onRespeak, onStartOver, onListen }) {
  const [editing, setEditing] = useState(null)
  const [incomeDraft, setIncomeDraft] = useState('')

  const catLabel = (c) => (c === 'General' ? t.catGeneral : c === 'Other' ? t.catOther : c)
  const rows = [
    { key: 'class_level', icon: 'menu_book', label: t.class, value: profile.class_level ? levelLabel(profile.class_level, t, lang) : null },
    { key: 'income', icon: 'payments', label: t.income, value: profile.income ? rupees(profile.income) : null },
    { key: 'category', icon: 'groups', label: t.category, value: profile.category ? catLabel(profile.category) : null },
  ]

  const chip = 'min-h-11 rounded-lg border-2 px-4 py-2 text-lg font-semibold'

  return (
    <div className="flex w-full flex-col gap-5">
      <div>
        <span className="inline-flex items-center gap-1 rounded-full bg-wash px-3 py-1 text-sm font-bold text-navy">
          <Icon name="graphic_eq" /> {t.heard}
        </span>
        <h2 className="mt-2 text-3xl font-extrabold text-ink">{t.heard}</h2>
        <p className="text-lg text-slate-600">{t.heardSub}</p>
      </div>

      {transcript && (
        <section className="rounded-2xl border border-line bg-white p-4 shadow-sm">
          <p className="mb-2 text-sm font-bold uppercase tracking-wide text-slate-500">{t.yourWords}</p>
          <p className="rounded-xl bg-wash p-3 text-lg italic">“{transcript}”</p>
          <div className="mt-3 flex gap-2">
            <button onClick={onListen} className="flex h-12 flex-1 items-center justify-center gap-2 rounded-lg bg-navy text-lg font-bold text-white">
              <Icon name="volume_up" /> {t.listen}
            </button>
            <button onClick={onRespeak} className="flex h-12 flex-1 items-center justify-center gap-2 rounded-lg bg-wash text-lg font-bold text-navy">
              <Icon name="mic" /> {t.respeak}
            </button>
          </div>
        </section>
      )}

      <section className="flex flex-col gap-3">
        <h3 className="text-xl font-bold">{t.verified}</h3>
        {rows.map((r) => (
          <div key={r.key} className="rounded-2xl border border-line bg-white p-4 shadow-sm">
            <div className="flex items-center gap-3">
              <span className={`flex h-12 w-12 shrink-0 items-center justify-center rounded-full ${r.value ? 'bg-wash text-navy' : 'bg-amber-soft text-amber-ink'}`}>
                <Icon name={r.icon} />
              </span>
              <div className="min-w-0 flex-1">
                <p className="text-sm font-semibold text-slate-500">{r.label}</p>
                <p className={`text-2xl font-extrabold ${r.value ? 'text-ink' : 'text-amber-ink'}`}>{r.value ?? t.notFound}</p>
              </div>
              <button
                onClick={() => {
                  setEditing(editing === r.key ? null : r.key)
                  setIncomeDraft(profile.income ? String(profile.income) : '')
                }}
                className="flex h-11 items-center gap-1 rounded-lg bg-wash px-3 text-base font-bold text-navy"
              >
                <Icon name="edit" /> {r.value ? t.change : t.pickOne}
              </button>
            </div>

            {editing === r.key && r.key === 'class_level' && (
              <div className="mt-3 flex flex-wrap gap-2">
                {LEVELS.map((n) => (
                  <button key={n} onClick={() => { onChange({ ...profile, class_level: n }); setEditing(null) }}
                    className={`${chip} ${profile.class_level === n ? 'border-navy bg-navy text-white' : 'border-slate-300 bg-white'}`}>
                    {levelLabel(n, t, lang)}
                  </button>
                ))}
              </div>
            )}
            {editing === r.key && r.key === 'category' && (
              <div className="mt-3 flex flex-wrap gap-2">
                {CATEGORIES.map((c) => (
                  <button key={c} onClick={() => { onChange({ ...profile, category: c }); setEditing(null) }}
                    className={`${chip} ${profile.category === c ? 'border-navy bg-navy text-white' : 'border-slate-300 bg-white'}`}>
                    {catLabel(c)}
                  </button>
                ))}
              </div>
            )}
            {editing === r.key && r.key === 'income' && (
              <div className="mt-3 flex gap-2">
                <input
                  inputMode="numeric"
                  value={incomeDraft}
                  onChange={(e) => setIncomeDraft(e.target.value.replace(/\D/g, ''))}
                  placeholder={t.enterIncome}
                  className="h-14 flex-1 rounded-lg border-2 border-slate-300 px-3 text-lg focus:border-electric focus:outline-none"
                />
                <button
                  onClick={() => { onChange({ ...profile, income: incomeDraft ? Number(incomeDraft) : null }); setEditing(null) }}
                  className="h-14 rounded-lg bg-navy px-5 text-lg font-bold text-white"
                >
                  {t.save}
                </button>
              </div>
            )}
          </div>
        ))}
      </section>

      <button onClick={onYes} className="flex min-h-14 items-center justify-center gap-2 rounded-xl bg-navy px-4 text-xl font-bold text-white shadow-lg">
        {t.viewSchemes} <Icon name="arrow_forward" />
      </button>
      <button onClick={onStartOver} className="flex min-h-12 items-center justify-center gap-2 rounded-xl bg-wash px-4 text-lg font-bold text-navy">
        <Icon name="restart_alt" /> {t.changeInfo}
      </button>
    </div>
  )
}

import Icon from './Icon'

const LANGS = [['mr', 'मराठी'], ['hi', 'हिंदी'], ['en', 'English']]

export default function LanguageBar({ lang, onChange }) {
  return (
    <div className="flex gap-2 overflow-x-auto pb-1">
      {LANGS.map(([code, label]) => {
        const on = lang === code
        return (
          <button
            key={code}
            onClick={() => onChange(code)}
            className={`flex h-12 shrink-0 items-center gap-2 rounded-full px-5 text-lg font-bold ${
              on ? 'bg-navy text-white' : 'border-2 border-navy bg-white text-navy'
            }`}
          >
            {on && <Icon name="check_circle" fill />}
            {label}
          </button>
        )
      })}
    </div>
  )
}

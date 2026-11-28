import Icon from './Icon'

export default function Header({ t, onListen }) {
  return (
    <header className="sticky top-0 z-10 flex items-center justify-between border-b border-line bg-white/95 px-4 py-3 backdrop-blur">
      <div className="flex items-center gap-2">
        <span className="flex h-10 w-10 items-center justify-center rounded-full bg-navy text-white">
          <Icon name="school" fill />
        </span>
        <span className="text-xl font-extrabold text-navy-deep">Yojana Voice</span>
      </div>
      <button
        onClick={onListen}
        className="flex h-10 items-center gap-1 rounded-full border border-navy bg-wash px-4 text-base font-bold text-navy"
      >
        <Icon name="volume_up" />
        {t.listenShort}
      </button>
    </header>
  )
}

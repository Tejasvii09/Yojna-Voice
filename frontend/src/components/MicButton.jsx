import Icon from './Icon'

export default function MicButton({ listening, onClick, label }) {
  return (
    <div className="flex justify-center py-2">
      <div className="rounded-full bg-wash p-5">
        <button
          onClick={onClick}
          aria-label={label}
          className={`flex h-32 w-32 items-center justify-center rounded-full bg-gradient-to-b from-electric to-navy text-white shadow-xl ${
            listening ? 'mic-glow' : ''
          }`}
        >
          <Icon name={listening ? 'stop' : 'mic'} fill className="text-6xl!" />
        </button>
      </div>
    </div>
  )
}

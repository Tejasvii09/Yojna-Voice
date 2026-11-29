import { useState, useRef, useEffect } from 'react'
import en from './i18n/en.json'
import mr from './i18n/mr.json'
import hi from './i18n/hi.json'
import Header from './components/Header'
import Icon from './components/Icon'
import LanguageBar from './components/LanguageBar'
import MicButton from './components/MicButton'
import ConfirmCard from './components/ConfirmCard'
import SchemeCard from './components/SchemeCard'
import DetailsView from './components/DetailsView'
import { listen, speak, speechSupported } from './lib/speech'
import { extract, match, getDemo } from './lib/api'
import { levelLabel, rupees } from './lib/format'

const STRINGS = { en, mr, hi }

export default function App() {
  const [lang, setLang] = useState('mr')
  const [stage, setStage] = useState('home') // home | listening | confirm | results | details
  const [transcript, setTranscript] = useState('')
  const [typed, setTyped] = useState('')
  const [showType, setShowType] = useState(!speechSupported)
  const [profile, setProfile] = useState(null)
  const [schemes, setSchemes] = useState([])
  const [selected, setSelected] = useState(null)
  const [message, setMessage] = useState(speechSupported ? '' : 'noMic')
  const [demos, setDemos] = useState([])
  const stopRef = useRef(null)
  const failures = useRef(0)
  const t = STRINGS[lang]

  useEffect(() => {
    getDemo().then(setDemos).catch(() => {})
  }, [])

  const schemeName = (s) => s.i18n?.[lang]?.name || s.name
  const schemeBenefit = (s) => s.i18n?.[lang]?.benefit || s.benefit

  function summary(p) {
    const parts = [
      p.class_level && levelLabel(p.class_level, t, lang),
      p.income && rupees(p.income),
      p.category,
    ].filter(Boolean)
    return `${t.heard}. ${parts.join(', ')}. ${t.confirmTitle}`
  }

  async function handleText(text) {
    setTranscript(text)
    setMessage('')
    try {
      const p = await extract(text, lang)
      setProfile(p)
      setStage('confirm')
      speak(summary(p), lang)
    } catch {
      setMessage('error')
      setStage('home')
    }
  }

  function startMic() {
    if (stage === 'listening') {
      stopRef.current?.()
      return
    }
    setMessage('')
    setTranscript('')
    setStage('listening')
    stopRef.current = listen(lang, {
      onInterim: setTranscript,
      onFinal: (text) => {
        failures.current = 0
        handleText(text)
      },
      onError: () => {
        failures.current += 1
        setStage('home')
        setMessage('unclear')
        if (failures.current >= 2) setShowType(true)
      },
    })
  }

  async function confirmYes() {
    try {
      const { class_level, income, category, state } = profile
      const res = await match({ class_level, income, category, state })
      const list = res.schemes || []
      setSchemes(list)
      setStage('results')
      speak(list.length ? `${list.length} ${t.found}. ${t.results}` : t.none, lang)
    } catch {
      setMessage('error')
      setStage('home')
    }
  }

  function reset() {
    window.speechSynthesis?.cancel()
    setStage('home')
    setProfile(null)
    setSchemes([])
    setSelected(null)
    setTranscript('')
    setTyped('')
    setMessage('')
  }

  const describe = (s) => `${schemeName(s)}. ${schemeBenefit(s)}. ${t.department}: ${s.i18n?.[lang]?.department || s.department}`

  return (
    <div className="min-h-screen bg-canvas">
      <Header t={t} onListen={() => speak(`${t.greeting}. ${t.subtitle}`, lang)} />
      <main className="mx-auto flex max-w-md flex-col gap-5 px-4 py-4">
        <LanguageBar lang={lang} onChange={setLang} />

        {message && (
          <p className="rounded-xl bg-red-50 p-3 text-center text-lg font-semibold text-red-800">{t[message]}</p>
        )}

        {(stage === 'home' || stage === 'listening') && (
          <>
            <section className="rounded-2xl bg-wash p-5">
              <h1 className="text-3xl font-extrabold leading-tight text-navy-deep">{t.greeting}</h1>
              <p className="mt-2 text-lg text-slate-700">{t.subtitle}</p>
            </section>

            <MicButton listening={stage === 'listening'} onClick={startMic} label={t.tap} />
            <p className="text-center text-2xl font-bold text-navy-deep">
              {stage === 'listening' ? t.listening : t.tap}
            </p>
            <p className="mx-auto flex items-center gap-2 rounded-full bg-white px-4 py-2 text-base font-semibold shadow-sm">
              <span className={`h-3 w-3 rounded-full ${speechSupported ? 'bg-emerald-ink' : 'bg-red-600'}`} />
              {t.micReady} • मराठी / हिंदी / EN
            </p>
            {transcript && <p className="rounded-xl bg-white p-4 text-xl italic shadow-sm">“{transcript}”</p>}

            {demos.length > 0 && (
              <section>
                <p className="mb-2 text-lg font-bold">{t.demoTitle}</p>
                <div className="flex flex-col gap-2">
                  {demos.map((d, i) => (
                    <button
                      key={i}
                      onClick={() => { setLang(d.lang); handleText(d.text) }}
                      className="flex min-h-14 items-center gap-3 rounded-xl border border-line bg-white p-3 text-left text-lg shadow-sm"
                    >
                      <Icon name="record_voice_over" className="text-navy" />
                      <span className="flex-1">{d.text}</span>
                      <Icon name="arrow_forward" className="text-electric" />
                    </button>
                  ))}
                </div>
              </section>
            )}

            <section className="rounded-2xl border border-line bg-white p-4 shadow-sm">
              <h2 className="mb-3 flex items-center gap-2 text-xl font-bold">
                <Icon name="help" className="text-electric" /> {t.sayTitle}
              </h2>
              {[
                ['menu_book', t.sayClassTitle, t.sayClassEx],
                ['payments', t.sayIncomeTitle, t.sayIncomeEx],
                ['groups', t.sayCategoryTitle, t.sayCategoryEx],
              ].map(([icon, title, ex]) => (
                <div key={title} className="mb-2 flex items-start gap-3 rounded-xl bg-canvas p-3">
                  <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-lg bg-wash text-navy">
                    <Icon name={icon} />
                  </span>
                  <div>
                    <p className="text-lg font-bold">{title}</p>
                    <p className="text-base text-slate-600">{ex}</p>
                  </div>
                </div>
              ))}
            </section>

            {showType ? (
              <div className="flex gap-2">
                <input
                  value={typed}
                  onChange={(e) => setTyped(e.target.value)}
                  placeholder={t.typePlaceholder}
                  className="h-14 min-w-0 flex-1 rounded-lg border-[1.5px] border-slate-300 bg-white px-3 text-lg focus:border-2 focus:border-electric focus:outline-none"
                />
                <button
                  onClick={() => typed.trim() && handleText(typed.trim())}
                  className="h-14 rounded-lg bg-navy px-5 text-lg font-bold text-white"
                >
                  {t.send}
                </button>
              </div>
            ) : (
              <button onClick={() => setShowType(true)} className="mx-auto flex items-center gap-2 text-lg font-bold text-navy underline">
                <Icon name="keyboard" /> {t.typeInstead}
              </button>
            )}
          </>
        )}

        {stage === 'confirm' && profile && (
          <ConfirmCard
            t={t}
            lang={lang}
            profile={profile}
            transcript={transcript}
            onChange={setProfile}
            onYes={confirmYes}
            onRespeak={startMic}
            onStartOver={reset}
            onListen={() => speak(summary(profile), lang)}
          />
        )}

        {stage === 'results' && (
          <>
            <div className="flex items-center justify-between">
              <h2 className="text-2xl font-extrabold text-ink">{schemes.length ? t.results : t.none}</h2>
              {schemes.length > 0 && (
                <span className="shrink-0 rounded-full bg-wash px-3 py-1 text-base font-bold text-navy">
                  {schemes.length} {t.found}
                </span>
              )}
            </div>
            {schemes.map((s) => (
              <SchemeCard
                key={s.id}
                t={t}
                lang={lang}
                scheme={s}
                onListen={() => speak(describe(s), lang)}
                onOpen={() => { setSelected(s); setStage('details') }}
              />
            ))}
            <p className="text-center text-sm text-slate-600">{t.verify}</p>
            <button onClick={reset} className="flex h-14 items-center justify-center gap-2 rounded-xl bg-navy text-xl font-bold text-white">
              <Icon name="mic" /> {t.again}
            </button>
          </>
        )}

        {stage === 'details' && selected && (
          <DetailsView
            t={t}
            lang={lang}
            scheme={selected}
            onBack={() => setStage('results')}
            onListen={() => speak(describe(selected), lang)}
          />
        )}
      </main>
    </div>
  )
}

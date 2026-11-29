const LOCALES = { mr: 'mr-IN', hi: 'hi-IN', en: 'en-IN' }
const SR = window.SpeechRecognition || window.webkitSpeechRecognition
export const speechSupported = !!SR

export function listen(lang, { onInterim, onFinal, onError }) {
  if (!SR) {
    onError('unsupported')
    return () => {}
  }
  const rec = new SR()
  rec.lang = LOCALES[lang] || 'en-IN'
  rec.interimResults = true
  rec.continuous = false
  let finalText = ''
  let failed = false

  rec.onresult = (e) => {
    let interim = ''
    for (let i = e.resultIndex; i < e.results.length; i++) {
      const piece = e.results[i][0].transcript
      if (e.results[i].isFinal) finalText += piece
      else interim += piece
    }
    onInterim(finalText + interim)
  }
  rec.onerror = (e) => {
    failed = true
    onError(e.error)
  }
  rec.onend = () => {
    if (failed) return
    if (finalText.trim()) onFinal(finalText.trim())
    else onError('no-speech')
  }
  rec.start()
  return () => rec.stop()
}

export function speak(text, lang) {
  if (!('speechSynthesis' in window)) return
  window.speechSynthesis.cancel()
  const u = new SpeechSynthesisUtterance(text)
  const voices = window.speechSynthesis.getVoices()
  const want = LOCALES[lang]
  const voice =
    voices.find((v) => v.lang === want) ||
    voices.find((v) => v.lang.startsWith(lang)) ||
    voices.find((v) => v.lang.startsWith('hi'))
  if (voice) {
    u.voice = voice
    u.lang = voice.lang
  } else {
    u.lang = want
  }
  window.speechSynthesis.speak(u)
}

export function levelLabel(n, t, lang) {
  if (n >= 8 && n <= 12) return lang === 'en' ? `Class ${n}` : `${n} ${t.classSuffix}`
  if (n === 13) return t.level13
  if (n === 14) return t.level14
  if (n === 15) return t.level15
  return null
}

export function rupees(n) {
  return '₹' + Number(n).toLocaleString('en-IN')
}

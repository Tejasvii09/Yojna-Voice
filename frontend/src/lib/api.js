import { MOCK_ON, mockDemo, mockProfile, mockSchemes } from './mock'

async function post(url, body) {
  const r = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
  if (!r.ok) throw new Error('API error ' + r.status)
  return r.json()
}

export const extract = (text, lang) =>
  MOCK_ON ? Promise.resolve(mockProfile) : post('/api/extract', { text, lang })

export const match = (profile) =>
  MOCK_ON ? Promise.resolve({ schemes: mockSchemes }) : post('/api/match', profile)

export async function getDemo() {
  if (MOCK_ON) return mockDemo
  const r = await fetch('/api/demo')
  if (!r.ok) throw new Error('demo failed')
  return (await r.json()).examples
}

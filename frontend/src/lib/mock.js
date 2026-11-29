// DEV ONLY: open http://localhost:5173/?mock=1 to preview the UI without the backend.
// This data is FAKE sample data. It is disabled in production builds.
export const MOCK_ON =
  import.meta.env.DEV && new URLSearchParams(window.location.search).has('mock')

export const mockDemo = [
  { lang: 'mr', text: 'मी बारावीत आहे, उत्पन्न दोन लाख आहे' },
  { lang: 'hi', text: 'मैं बारहवीं में हूँ, आमदनी डेढ़ लाख है' },
  { lang: 'en', text: 'I am in Class 12, income 3 lakh, General' },
]

export const mockProfile = {
  class_level: 12, income: 200000, category: null, state: 'Maharashtra',
  missing: ['category'], confidence: 0.67,
}

export const mockSchemes = [
  {
    id: 'sample-1', name: 'SAMPLE Scheme A (not real data)',
    benefit: 'Sample benefit text for UI preview only.',
    minLevel: 11, maxLevel: 14, incomeLimit: 250000, categories: ['OBC', 'SC'],
    documents: ['Aadhaar card', 'Income certificate', 'Marksheet'],
    department: 'Sample Department', lastDate: null,
    applyUrl: 'https://example.com', needsCheck: ['category'], i18n: {},
  },
  {
    id: 'sample-2', name: 'SAMPLE Scheme B (not real data)',
    benefit: 'Another sample benefit for UI preview only.',
    minLevel: 8, maxLevel: 12, incomeLimit: null, categories: [],
    documents: ['Aadhaar card', 'School certificate'],
    department: 'Sample Department 2', lastDate: '2026-12-31',
    applyUrl: 'https://example.com', needsCheck: [], i18n: {},
  },
]

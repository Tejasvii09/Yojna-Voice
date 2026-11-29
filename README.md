# Yojana Voice

A voice-first scholarship finder for students in Maharashtra. A student speaks or types a sentence in Marathi, Hindi or English, for example "I am in Class 12, OBC, family income 2 lakh". The app works out their class, income and category, then shows the scholarships they may qualify for, with the documents they need and a link to the official portal.

> **Note:** Scheme data is a draft compiled from MahaDBT pages and circulars. Always confirm eligibility, amounts and deadlines on the official portal before applying: https://mahadbt2.maharashtra.gov.in/

## How it works

1. **Speak or type.** The browser's speech recognition (Chrome recommended) turns speech into text. Typing and demo buttons are the fallback.
2. **Understand.** `backend/extract.py` reads the sentence with rules only (no API key, no AI service). It handles Marathi, Hindi and English, Devanagari or Roman letters, and numbers such as "दोन लाख", "डेढ़ लाख", "2,50,000".
3. **Confirm.** The user sees what was understood and can correct it. Missing details are asked with tappable choices.
4. **Match.** `backend/eligibility.py` compares the profile with `backend/data/schemes.json`. A clear mismatch removes a scheme. Missing information keeps it with a "Check details" badge.
5. **Apply.** Each scheme shows the benefit, a document checklist in the user's language, and a link to the official portal.

## Tech stack

| Part | Technology |
|---|---|
| Frontend | React + Vite + Tailwind CSS |
| Backend | Python, FastAPI, Uvicorn |
| Understanding | Rule-based parser (Marathi / Hindi / English) |
| Data | `backend/data/schemes.json` |
| Packaging | Docker |

## How to use

1. Open http://localhost:3000.
2. Pick a language (Marathi, Hindi or English).
3. Tap the mic and say a sentence, or tap one of the demo examples.
4. Check what the app understood and confirm it.
5. Read or listen to the matching schemes, then open the official portal to apply.

## Optional keys

The app works with no keys and no `.env` file. The variables in `.env.example` only enable optional upgrades:

- `SARVAM_API_KEY`, `BHASHINI_USER_ID`, `BHASHINI_API_KEY`: better speech-to-text for Indian languages. Without them, the browser's built-in speech is used.
- `LLM_API_KEY`: reserved for optional AI help. Eligibility is always decided by code, never by AI.

If a key is not set, the feature shows "key not set" and the rest of the app keeps working.## Run with Docker (recommended)

```bash
git clone https://github.com/Tejasvii09/Yojna-Voice.git
cd Yojna-Voice
docker compose up --build
```

Open http://localhost:3000. No `.env` file or API key is needed.

## Run without Docker

Backend:

```bash
cd backend
python -m venv .venv
source .venv/Scripts/activate      # Windows Git Bash. On Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Frontend (second terminal):

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. Frontend-only demo with sample data: http://localhost:5173/?mock=1 (development builds only).

## Tests

```bash
cd backend
python -m unittest -v
```

Covers sentence parsing, eligibility rules and validation of every scheme record (missing fields, translation counts, dates).

## Project structure

```
backend/
  main.py            API routes
  extract.py         sentence -> profile (class, income, category)
  eligibility.py     profile + schemes -> matches
  speech.py          speech helpers
  data/schemes.json  scheme records (English, Marathi, Hindi)
  test_*.py          unit tests
frontend/
  src/components/    Header, MicButton, LanguageBar, ConfirmCard, SchemeCard, DetailsView
  src/lib/           api, speech, formatting, mock data
```

## Supported schemes (draft)

Post-matric and freeship schemes from MahaDBT for SC, ST and OBC students, and the Rajarshi Chhatrapati Shahu Maharaj Shikshan Shulkh Shishyavrutti Yojana for economically weaker students. See `schemes.json` for the exact list and sources.

## Known limitations

- Scholarship rules and income limits change. Every record has a source note and no deadline is hard-coded; the app tells users to check the portal.
- The OBC income limit differs between sources (₹1.5 lakh and ₹2.5 lakh). Verify on the live portal.
- Mostly covers courses after Class 12 (CAP-based professional and technical courses). School-level schemes are planned.
- Hostel, minority and disability schemes are not included yet because the app does not ask for those details.
- Speech recognition accuracy depends on the browser and the device. Marathi is weaker than Hindi or English.
- Marathi and Hindi text was written without a native-speaker review yet.
- MahaDBT and CAP are being merged by the state, so the application process may change.

## Roadmap

- Class 8 to 10 and other school-level schemes
- EWS and SEBC category options
- More schemes: minority, hostel allowance, disability
- Native-speaker review of translations
- Reading scheme details aloud for low-literacy users

## Team

- Sanket Mohite: frontend, extraction, eligibility, scheme data
- Tejasvi Dabade: backend setup, Docker, README


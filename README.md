  # Yojana Voice

  A voice-first scholarship finder for students and parents in Maharashtra. A student speaks or types a sentence in Marathi, Hindi or English, for example "I am in Class 12, OBC, family income 1.5 lakh". The app works out their class, income and category, then shows the scholarships they may qualify for, with the documents they need and a link to the official portal.

  Built for the Scaler x Wispr Flow hackathon, Round 2 (theme: Inclusive education).

  > **Note:** Scheme data is a draft compiled from MahaDBT pages and circulars. Always confirm eligibility, amounts and deadlines on the official portal before applying: https://mahadbt2.maharashtra.gov.in/

  ## The problem

  Maharashtra runs many post-Class 10 scholarship schemes through the MahaDBT portal. Each has its own income limit, category, course type and document list, written in long pages that families must read and type into. Families who can speak their language but find English portals, forms and typing hard miss schemes, bring wrong documents, or give up.

  ## How it works

  1. **Speak or type.** The browser's speech recognition (Chrome recommended) turns speech into text. Typing and one-tap demo examples are the fallback.
  2. **Understand.** `backend/extract.py` reads the sentence with rules only (no API key, no AI service). It handles Marathi, Hindi and English, Devanagari or Roman letters, and numbers such as "दोन लाख", "डेढ़ लाख", "2,50,000".
  3. **Confirm.** The user sees what was understood and can correct it. Missing details are asked with tappable choices.
  4. **Match.** `backend/eligibility.py` compares the profile with `backend/data/schemes.json`. A clear mismatch removes a scheme. Missing information keeps it with a "Check details" badge. The AI never decides eligibility.
  5. **Apply.** Each scheme shows the benefit, a document checklist in the user's language, and a link to the official portal. Results can be read aloud.

  ## Tech stack

  | Part | Technology |
  |---|---|
  | Frontend | React + Vite + Tailwind CSS |
  | Backend | Python, FastAPI, Uvicorn |
  | Voice | Browser Web Speech API (speech to text and text to speech) |
  | Understanding | Rule-based parser (Marathi / Hindi / English) |
  | Data | `backend/data/schemes.json` |
  | Packaging | Docker (one container serves the API and the built frontend) |

  ## How to use

  1. Open http://localhost:3000.
  2. Pick a language (Marathi, Hindi or English).
  3. Tap the mic and say a sentence, or tap one of the demo examples.
  4. Check what the app understood and confirm it.
  5. Read or listen to the matching schemes, then open the official portal to apply.

  ## Optional keys

 ## Optional keys

The app works with no keys and no `.env` file. The variables in `.env.example` are placeholders for a planned speech upgrade. The current build does not use them:

- `SARVAM_API_KEY`, `BHASHINI_USER_ID`, `BHASHINI_API_KEY`: reserved for better speech-to-text for Indian languages. Today the browser's built-in speech is used.
- `LLM_API_KEY`: reserved for optional AI help. Eligibility is always decided by code, never by AI.

If a key is not set, the app keeps working. The speech endpoint just answers "key not set".


  
  ## Run with Docker (recommended)

  ```bash
  git clone https://github.com/Tejasvii09/Yojna-Voice.git
  cd Yojna-Voice
  docker compose up --build
  ```

  Open http://localhost:3000. No `.env` file or API key is needed. Use Chrome and allow the microphone when asked (the microphone works on `localhost` and on HTTPS sites).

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

  Open http://localhost:5173. Frontend-only preview with fake sample data: http://localhost:5173/?mock=1 (development builds only, never in production).

  

  ## Deploy (Render)

  The app is one Docker container, so it deploys as a Render Web Service.

  1. Sign in at https://render.com with the GitHub account that owns the repository.
  2. New > Web Service > select this repository, branch `main`.
  3. Render detects the `Dockerfile`. Choose the Free instance type. No environment variables are needed.
  4. Set the health check path to `/api/health` and create the service.

  The container listens on the `PORT` that Render provides (default 3000 locally). Render's free instances sleep after 15 minutes without traffic, so the first request after a pause is slow. Render serves HTTPS, which Chrome requires for the microphone.

  ## Tests

  ```bash
  cd backend
  python -m unittest -v
  ```

  44 tests cover sentence parsing, eligibility rules and validation of every scheme record (missing fields, translation counts, dates).

  ## API

  | Endpoint | Purpose |
  |---|---|
  | `GET /api/health` | Health check |
  | `GET /api/demo` | Three example sentences (Marathi, Hindi, English) |
  | `POST /api/extract` | `{text, lang}` to class level, income, category and missing fields |
  | `POST /api/match` | Profile to matching schemes, each with `needsCheck` |
  | `POST /api/transcribe` | Optional server-side speech to text; returns "key not set" without a key |

  ## Project structure

  ```
  Dockerfile, docker-compose.yml, .env.example, .dockerignore
  backend/
    main.py            API routes and static file serving
    extract.py         sentence -> profile (class, income, category)
    eligibility.py     profile + schemes -> matches
    speech.py          optional speech provider hook (stub)
    data/schemes.json  scheme records (English, Marathi, Hindi)
    test_*.py          unit tests
  frontend/
    src/components/    Header, MicButton, LanguageBar, ConfirmCard, SchemeCard, DetailsView
    src/lib/           api, speech, formatting, mock data
    src/i18n/          Marathi, Hindi, English interface text
  ```

  ## Supported schemes (draft, 7)

  From MahaDBT scheme pages and circulars, for students taking admission to professional and degree courses:

  - Government of India Post-Matric Scholarship (SC)
  - Post-Matric Tuition and Examination Fee, Freeship (SC, income above 2.5 lakh)
  - Post-Matric Scholarship, Government of India (ST)
  - Tuition and Examination Fee, Freeship (ST, income above 2.5 lakh)
  - Post-Matric Scholarship for OBC students
  - Rajarshi Chhatrapati Shahu Maharaj Shikshan Shulkh Shishyavrutti Yojana, Directorate of Technical Education (Open, SEBC, EWS)
  - The same scheme under the Directorate of Higher Education (Open, SEBC, EWS)

  Each record in `schemes.json` has a source link, a last-checked date and a note.

  ## Known limitations

  - Scholarship rules and income limits change. No deadline is hard-coded; the app tells users to check the portal.
  - The OBC post-matric income limit differs between sources (1.5 lakh and 2.5 lakh). The data uses 2.5 lakh from the scheme page; verify on the live portal.
  - Mostly covers courses after Class 12. School-level schemes (Class 8 to 10) are not included yet.
  - Hostel, minority and disability schemes are not included because the app does not ask for those details.
  - Speech recognition accuracy depends on the browser and device. Marathi is weaker than Hindi or English.
  - Marathi and Hindi text was written without a native-speaker review yet.
  - MahaDBT and CAP are being merged by the state, so the application process may change.

  ## Roadmap

  - Class 8 to 10 and other school-level schemes
  - More schemes: minority, hostel allowance, disability
  - Native-speaker review of translations
  - Optional Bhashini or Sarvam speech upgrade for better Marathi accuracy
  - Reading scheme details aloud step by step for low-literacy users

  ## Team

  - Sanket Mohite (@SanketMohite01): frontend, extraction, eligibility, scheme data
- Tejasvi Dabade (@Tejasvii09): backend setup, Docker, README

## License

  See `LICENSE`.

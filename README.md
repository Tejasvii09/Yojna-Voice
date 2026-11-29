# Yojana Voice

A voice-first scholarship finder for students and parents in Maharashtra. Speak or type a sentence in Marathi, Hindi or English, for example _"I am in Class 12, OBC, family income 1.5 lakh"_. The app works out your class, income and category, then shows the scholarships you may qualify for, the documents you need, and a link to the official portal.

Built for the Scaler x Wispr Flow hackathon, Round 2 (theme: Inclusive education).

[Live demo](https://yojana-voice.onrender.com/)

> **Note:** Scheme data is a draft compiled from MahaDBT pages and circulars. Always confirm eligibility, amounts and deadlines on the official portal: https://mahadbt2.maharashtra.gov.in/

## The problem

Maharashtra offers many post-Class 10 scholarships through the MahaDBT portal. Each has its own income limit, category, course type and document list, in long pages that families must read and type into. Families who speak their language but find English portals, forms and typing hard miss schemes, bring wrong documents, or give up.

## How it works

1. **Speak or type.** Chrome's built-in speech recognition turns speech into text. Typing and one-tap demo examples are the backup.
2. **Understand.** `backend/extract.py` reads the sentence with plain rules (no API key, no AI service). It handles Marathi, Hindi and English, Devanagari or Roman letters, and numbers like "दोन लाख", "डेढ़ लाख" and "2,50,000".
3. **Confirm.** The user sees what was understood and can correct it with a tap.
4. **Match.** `backend/eligibility.py` compares the profile with `backend/data/schemes.json`. A clear mismatch removes a scheme; missing information keeps it with a "Check details" badge. The AI never decides eligibility.
5. **Apply.** Each scheme shows its benefit, a document checklist in the user's language, and the official apply link. Results can be read aloud.

## Tech stack

React, Vite and Tailwind CSS (frontend) · Python and FastAPI (backend) · browser Web Speech API (voice) · rule-based parser · Docker (one container serves the API and the built frontend).

## Run it

**With Docker (recommended):**

```bash
git clone https://github.com/Tejasvii09/Yojna-Voice.git
cd Yojna-Voice
docker compose up --build
```

Open http://localhost:3000. No `.env` file or API key is needed. Use Chrome and allow the microphone when asked.

**Without Docker:**

```bash
# terminal 1: backend
cd backend
python -m venv .venv
source .venv/Scripts/activate      # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# terminal 2: frontend
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. For a frontend-only preview with fake sample data (development only), use http://localhost:5173/?mock=1.

**Tests:** `cd backend && python -m unittest -v` (44 tests: sentence parsing, eligibility rules, and checks on every scheme record).

## Deploy (Render)

New > Web Service > connect this repository > runtime **Docker** > Free instance > health check path `/api/health`. The container listens on Render's `PORT` (3000 locally). Free instances sleep after 15 minutes idle, so the first request can be slow. Render serves HTTPS, which Chrome needs for the microphone.

## Supported schemes (draft, 7)

For students taking admission to professional and degree courses:

- Government of India Post-Matric Scholarship, and fee freeship above 2.5 lakh (SC)
- Post-Matric Scholarship, and fee freeship above 2.5 lakh (ST)
- Post-Matric Scholarship for OBC students
- Rajarshi Chhatrapati Shahu Maharaj Shikshan Shulkh Shishyavrutti Yojana, under the Directorate of Technical Education and the Directorate of Higher Education (Open, SEBC, EWS)

Each record in `schemes.json` has a source link, a last-checked date and a note, in English, Marathi and Hindi.

## Known limitations

- Rules and income limits change. No deadline is hard-coded; the app tells users to check the portal.
- The OBC income limit differs between sources (1.5 and 2.5 lakh). The data uses 2.5 lakh from the scheme page; verify on the portal.
- Covers mostly courses after Class 12. School-level schemes (Class 8 to 10) are not included yet.
- Hostel, minority and disability schemes are left out because the app does not ask for those details.
- Speech accuracy depends on the browser and device; Marathi is weaker than Hindi or English.
- Marathi and Hindi text has not had a native-speaker review yet.

## Roadmap

School-level schemes · more schemes (minority, hostel, disability) · native-speaker review of translations · optional Bhashini or Sarvam speech upgrade for better Marathi (placeholders are in `.env.example`; the current build does not use them).

## Team

- Sanket Mohite ([@SanketMohite01](https://github.com/SanketMohite01)): frontend, extraction, eligibility, scheme data
- Tejasvi ([@Tejasvii09](https://github.com/Tejasvii09)): backend setup, Docker

## License

MIT. See `LICENSE`.

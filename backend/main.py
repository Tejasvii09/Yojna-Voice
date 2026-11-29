import json
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from extract import extract_profile
from eligibility import match_schemes
from speech import transcribe_audio

BASE = Path(__file__).parent
SCHEMES = json.loads((BASE / "data" / "schemes.json").read_text(encoding="utf-8"))

app = FastAPI(title="Yojana Voice")
app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])

class ExtractIn(BaseModel):
    text: str
    lang: str = "en"

class Profile(BaseModel):
    class_level: int | None = None
    income: int | None = None
    category: str | None = None
    state: str = "Maharashtra"

DEMO = [
  {"lang": "mr", "text": "मी बारावीत आहे, आम्ही ओबीसी आहोत, आमचं वार्षिक उत्पन्न दीड लाख आहे, मला कोणती शिष्यवृत्ती मिळेल?"},
  {"lang": "hi", "text": "मैं बारहवीं में हूँ, हम एससी हैं, हमारी सालाना आमदनी डेढ़ लाख है, मुझे कौन सी स्कॉलरशिप मिल सकती है?"},
  {"lang": "en", "text": "I am in Class 12, we are General category, family income is 3 lakh a year, which scholarship can I get?"},
]

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/demo")
def demo():
    return {"examples": DEMO}

@app.post("/api/extract")
def extract(body: ExtractIn):
    return extract_profile(body.text, body.lang)

@app.post("/api/match")
def match(profile: Profile):
    return {"schemes": match_schemes(profile.model_dump(), SCHEMES)}

@app.post("/api/transcribe")
async def transcribe(lang: str = Form("en"), audio: UploadFile = File(...)):
    data = await audio.read()
    return JSONResponse(transcribe_audio(data, lang))

# Serve the built React app. Keep this LAST, after all /api routes.
STATIC = BASE / "static"
if STATIC.exists():
    app.mount("/", StaticFiles(directory=STATIC, html=True), name="static")


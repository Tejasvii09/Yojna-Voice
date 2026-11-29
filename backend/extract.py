"""Rule-based extraction: a spoken or typed sentence -> student profile.

Works with no API key. Understands English, Hindi and Marathi (Devanagari
or Roman letters) and sentences that mix them.

Returns:
  {"class_level": int|None, "income": int|None, "category": str|None,
   "state": "Maharashtra", "missing": [...], "confidence": float}

class_level: 8-12 = school class, 13 = Diploma/ITI, 14 = UG, 15 = PG.
income: yearly family income in rupees.
category: General / OBC / SC / ST / EWS / SEBC / Other.
"""
import re

# ---------- text clean-up ----------
DEV_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
NUKTA_MAP = str.maketrans({"\u095b": "ज", "\u095c": "ड", "\u095d": "ढ", "\u095e": "फ"})
TOKEN_RE = re.compile(r"\d+(?:\.\d+)?|[^\s\d,.;:!?()\"'।/\-]+")


def _dev(s: str) -> str:
    """Normalise Devanagari spelling variants (nukta, chandrabindu)."""
    return s.translate(NUKTA_MAP).replace("\u093c", "").replace("\u0901", "\u0902")


def _tokens(text: str) -> list:
    s = text.lower().translate(DEV_DIGITS)
    s = _dev(s)
    s = re.sub(r"(?<=\d),(?=\d)", "", s)  # 2,00,000 -> 200000
    return TOKEN_RE.findall(s)


def _set(*words):
    return {_dev(w) for w in words}


# ---------- numbers ----------
_RAW_NUM = {
    # English
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
    "eight": 8, "nine": 9, "ten": 10, "twelve": 12, "fifteen": 15, "twenty": 20,
    "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70,
    "eighty": 80, "ninety": 90, "half": 0.5,
    # Hindi / Marathi in Roman letters
    "ek": 1, "do": 2, "don": 2, "teen": 3, "char": 4, "paanch": 5, "panch": 5,
    "paach": 5, "chhe": 6, "saha": 6, "saat": 7, "aath": 8, "nau": 9, "das": 10,
    "daha": 10, "dedh": 1.5, "deed": 1.5, "dhai": 2.5, "adhai": 2.5, "adich": 2.5,
    "bees": 20, "tees": 30, "pachas": 50,
    # Devanagari
    "एक": 1, "दो": 2, "दोन": 2, "तीन": 3, "चार": 4, "पाच": 5, "पांच": 5,
    "छह": 6, "छे": 6, "सहा": 6, "सात": 7, "आठ": 8, "नौ": 9, "नऊ": 9, "दस": 10,
    "दहा": 10, "पंधरा": 15, "पंद्रह": 15, "वीस": 20, "बीस": 20, "पंचवीस": 25,
    "पच्चीस": 25, "तीस": 30, "चाळीस": 40, "चालीस": 40, "पन्नास": 50, "पचास": 50,
    "साठ": 60, "सत्तर": 70, "ऐंशी": 80, "अस्सी": 80, "नव्वद": 90, "नब्बे": 90,
    "डेढ": 1.5, "दीड": 1.5, "ढाई": 2.5, "अढाई": 2.5, "अडीच": 2.5,
}
WORD_NUM = {_dev(k): v for k, v in _RAW_NUM.items()}
SADE = _set("sade", "saade", "साडे", "साढे")  # "साडेतीन" = 3.5

LAKH = _set("lakh", "lakhs", "lac", "lacs", "लाख", "लाखो", "लाखों", "लाखाचे", "लाखांचे")
THOUSAND = _set("hazaar", "hazar", "hajar", "thousand", "k", "हजार", "हजारो", "हजारों")
MONTH = _set("month", "monthly", "महिना", "महिन्याला", "महिन्याचे", "महीना",
             "महीने", "मासिक", "महिन्यात")


def _val(tok):
    """Number value of a token (digits or number word), else None."""
    if re.fullmatch(r"\d+(?:\.\d+)?", tok):
        return float(tok)
    if tok in WORD_NUM:
        return WORD_NUM[tok]
    for p in SADE:
        if tok.startswith(p) and tok[len(p):] in WORD_NUM:
            return WORD_NUM[tok[len(p):]] + 0.5
    return None


def parse_income(tokens):
    total, found = 0.0, False
    for i, tok in enumerate(tokens):
        mult = 100000 if tok in LAKH else 1000 if tok in THOUSAND else None
        if mult is None or i == 0:
            continue
        v = _val(tokens[i - 1])
        if v is None:
            continue
        if i >= 2 and tokens[i - 2] in SADE:
            v += 0.5
        total += v * mult
        found = True
    if not found:  # plain number like 200000
        for tok in tokens:
            if re.fullmatch(r"\d+", tok) and int(tok) >= 1000:
                total, found = float(tok), True
                break
    if not found:
        return None
    if any(t in MONTH for t in tokens):
        total *= 12
    return int(round(total))


# ---------- class / education level ----------
CLASS_PREFIXES = [
    ("आठवी", 8), ("नववी", 9), ("नौवी", 9), ("दहावी", 10), ("दसवी", 10),
    ("अकरावी", 11), ("ग्यारहवी", 11), ("बारावी", 12), ("बारहवी", 12),
    ("aathvi", 8), ("athvi", 8), ("navvi", 9), ("nauvi", 9), ("dahavi", 10),
    ("dasvi", 10), ("akravi", 11), ("akarawi", 11), ("gyarah", 11),
    ("barawi", 12), ("baravi", 12), ("barahvi", 12),
    ("eighth", 8), ("ninth", 9), ("tenth", 10), ("eleventh", 11), ("twelfth", 12),
]
CLASS_PREFIXES = [(_dev(p), n) for p, n in CLASS_PREFIXES]

DIPLOMA = _set("diploma", "iti", "polytechnic", "डिप्लोमा", "आयटीआय", "आईटीआई")
UG = _set("graduation", "graduate", "degree", "bachelor", "bachelors", "ba", "bsc",
          "bcom", "btech", "bba", "bca", "engineering", "ug", "undergraduate",
          "पदवी", "पदवीत", "ग्रॅज्युएशन", "ग्रेजुएशन", "स्नातक", "डिग्री",
          "बीए", "बीएससी", "बीकॉम", "इंजिनिअरिंग", "इंजीनियरिंग")
PG = _set("pg", "postgraduate", "postgraduation", "masters", "master", "ma", "msc",
          "mcom", "mtech", "mba", "mca", "पदव्युत्तर", "एमए", "एमएससी", "एमबीए",
          "स्नातकोत्तर")
DONE_WORDS = _set("passed", "completed", "finished", "after", "पास", "नंतर", "बाद",
                  "झाली", "झाले", "पूर्ण")


def _school_class(tokens):
    for i, tok in enumerate(tokens):
        if re.fullmatch(r"\d+", tok) and 8 <= int(tok) <= 12:
            nxt = tokens[i + 1] if i + 1 < len(tokens) else ""
            if nxt in LAKH or nxt in THOUSAND:
                continue  # that number is income, not a class
            return int(tok)
    for tok in tokens:
        for prefix, n in CLASS_PREFIXES:
            if tok.startswith(prefix):
                return n
    return None


def parse_class(tokens):
    s = set(tokens)
    higher = None
    if (s & PG) or ("post" in s and (s & UG)):
        higher = 15
    elif s & UG:
        higher = 14
    elif s & DIPLOMA:
        higher = 13
    school = _school_class(tokens)
    if school and higher:
        # "I passed 12th, now in BA" -> higher; "I am in class 12 ... engineering" -> class
        return higher if (s & DONE_WORDS) else school
    return school or higher


def _is_ordinal_suffix(tokens, i):
    """True for the 'st' in 1st, 21st, 31st (not 11st, and not a big number)."""
    if i == 0 or not re.fullmatch(r"\d+", tokens[i - 1]):
        return False
    n = int(tokens[i - 1])
    return n % 10 == 1 and n % 100 != 11 and n < 100


# ---------- category ----------
def parse_category(tokens):
    s = set(tokens)
    joined = " ".join(tokens)
    if any(k in joined for k in ("scheduled tribe", "जमाती", "जनजाति", "आदिवासी")) \
            or s & _set("adivasi", "tribal", "एसटी"):
        return "ST"
    if "scheduled caste" in joined or "अनुसूचित जाती" in joined or "अनुसूचित जाति" in joined \
            or s & _set("sc", "एससी"):
        return "SC"
    if s & _set("obc", "ओबीसी", "backward"):
        return "OBC"
    if s & _set("sebc", "एसईबीसी"):
        return "SEBC"
    if s & _set("ews", "ईडब्ल्यूएस"):
        return "EWS"
    for i, tok in enumerate(tokens):
        if tok == "st" and not _is_ordinal_suffix(tokens, i):
            return "ST"  # "st" alone, but not "1st" / "21st"
    if s & _set("general", "open", "जनरल", "सामान्य", "खुला", "खुल्या", "ओपन"):
        return "General"
    if s & _set("vjnt", "vj", "nt", "sbc", "विमुक्त", "भटक्या"):
        return "Other"
    return None


# ---------- main entry ----------
def extract_profile(text: str, lang: str = "en") -> dict:
    tokens = _tokens(text or "")
    class_level = parse_class(tokens)
    income = parse_income(tokens)
    category = parse_category(tokens)
    values = {"class_level": class_level, "income": income, "category": category}
    missing = [k for k, v in values.items() if v is None]
    return {
        **values,
        "state": "Maharashtra",
        "missing": missing,
        "confidence": round((3 - len(missing)) / 3, 2),
    }

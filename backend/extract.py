def extract_profile(text: str, lang: str) -> dict:
    return {"class_level": None, "income": None, "category": None,
            "state": "Maharashtra", "missing": ["class_level", "income", "category"],
            "confidence": 0.0}
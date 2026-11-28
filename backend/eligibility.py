"""Plain-code eligibility rules. The AI never decides eligibility.

match_schemes(profile, schemes) -> list of schemes the student may get.

profile: {"class_level": int|None, "income": int|None,
          "category": str|None, "state": str}
Scheme income rules: "incomeLimit" = at most this much, "incomeMin" = strictly
more than this (used for freeship schemes that start above a limit).
A scheme is DROPPED only when a known profile value clearly fails a rule.
If a profile value is missing (None), the scheme is kept and the field name
is added to "needsCheck" so the app can say "check details".
"""
from copy import deepcopy


def _state_ok(profile, scheme):
    states = scheme.get("states") or []
    if not states or "All India" in states:
        return True
    return (profile.get("state") or "Maharashtra") in states


def match_schemes(profile: dict, schemes: list) -> list:
    level = profile.get("class_level")
    income = profile.get("income")
    category = profile.get("category")
    results = []

    for s in schemes:
        if not _state_ok(profile, s):
            continue

        needs = []

        lo, hi = s.get("minLevel"), s.get("maxLevel")
        if lo is not None and hi is not None:
            if level is None:
                needs.append("class_level")
            elif not (lo <= level <= hi):
                continue

        limit = s.get("incomeLimit")   # income must be <= limit
        floor = s.get("incomeMin")     # income must be > floor ("above 2.5 lakh")
        if limit is not None or floor is not None:
            if income is None:
                needs.append("income")
            elif limit is not None and income > limit:
                continue
            elif floor is not None and income <= floor:
                continue

        cats = s.get("categories") or []
        if cats:
            if category is None:
                needs.append("category")
            elif category not in cats:
                continue

        item = deepcopy(s)
        item["needsCheck"] = needs
        results.append(item)

    results.sort(key=lambda x: (len(x["needsCheck"]), x.get("name", "")))
    return results

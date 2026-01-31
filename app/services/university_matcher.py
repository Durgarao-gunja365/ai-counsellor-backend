from app.models.profile import Profile
from app.services.university_provider import fetch_universities

DEFAULT_COUNTRIES = [
    "india",
    "united states",
    "canada",
    "united kingdom",
    "australia"
]


def evaluate_profile_strength(profile: Profile) -> str:
    score = 0

    if profile.gpa:
        try:
            gpa = float(profile.gpa)
            if gpa >= 8.5:
                score += 2
            elif gpa >= 7.0:
                score += 1
        except ValueError:
            pass

    if profile.ielts_status == "completed":
        score += 1
    if profile.gre_status == "completed":
        score += 1

    if profile.sop_status == "ready":
        score += 2
    elif profile.sop_status == "draft":
        score += 1

    if score >= 5:
        return "strong"
    if score >= 3:
        return "average"
    return "weak"


def normalize_country(c: str) -> str:
    return c.strip().lower()


def match_universities(profile: Profile):
    data = fetch_universities()
    strength = evaluate_profile_strength(profile)

    # ✅ SAFE FALLBACK
    preferred_countries = (
        [normalize_country(c) for c in profile.preferred_countries]
        if profile.preferred_countries
        else DEFAULT_COUNTRIES
    )

    try:
        gpa = float(profile.gpa) if profile.gpa else 7.0
    except ValueError:
        gpa = 7.0

    dream, target, safe = [], [], []

    for u in data:
        if normalize_country(u.get("country", "")) not in preferred_countries:
            continue

        name = u.get("name")
        if not name:
            continue

        if gpa >= 8.5:
            dream.append(name)
        elif gpa >= 7.0:
            target.append(name)
        else:
            safe.append(name)

    return strength, {
        "dream": dream[:5],
        "target": target[:5],
        "safe": safe[:5],
    }

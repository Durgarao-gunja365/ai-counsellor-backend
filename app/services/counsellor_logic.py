def recommend_universities(data):
    dream, target, safe = [], [], []

    for country in data.preferred_countries:
        if data.gpa >= 8.5:
            dream.append(f"Top University in {country}")
            target.append(f"Good Public University in {country}")
        elif data.gpa >= 7.0:
            target.append(f"Public University in {country}")
            safe.append(f"Private University in {country}")
        else:
            safe.append(f"Community College in {country}")

    return {
        "dream": dream[:3],
        "target": target[:3],
        "safe": safe[:3]
    }


def counsellor_reasoning(data):
    return (
        f"Based on your GPA ({data.gpa}) and budget ({data.budget_range}), "
        f"universities in {', '.join(data.preferred_countries)} are suitable. "
        "You should focus on SOP and exam readiness next."
    )

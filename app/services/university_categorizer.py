def categorize_universities(universities, profile):
    dream, target, safe = [], [], []

    for uni in universities:
        if uni["rank"] <= 10:
            dream.append(uni["name"])
        elif uni["rank"] <= 50:
            target.append(uni["name"])
        else:
            safe.append(uni["name"])

    return {
        "dream": dream,
        "target": target,
        "safe": safe
    }

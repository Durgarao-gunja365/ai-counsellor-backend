def acceptance_probability(profile, university_rank):
    score = 0

    # GPA
    if profile.gpa and float(profile.gpa) >= 8.5:
        score += 30
    elif profile.gpa:
        score += 20

    # Exams
    if profile.ielts_status.name == "COMPLETED":
        score += 20
    if profile.gre_status.name == "COMPLETED":
        score += 20

    # University competitiveness
    if university_rank <= 10:
        score -= 30
    elif university_rank <= 50:
        score -= 15

    if score >= 50:
        return "High"
    elif score >= 30:
        return "Medium"
    return "Low"

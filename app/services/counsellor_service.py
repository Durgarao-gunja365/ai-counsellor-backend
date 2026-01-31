def generate_counsellor_response(profile, stage, universities, tasks):
    insights = []
    risks = []
    actions = []

    # 🎓 Academics
    if profile.gpa:
        try:
            gpa = float(profile.gpa)
            if gpa >= 8.5:
                insights.append("Your academic performance is strong and competitive.")
            elif gpa >= 7.0:
                insights.append("Your academics are decent but should be supported with a strong SOP.")
                risks.append("Mid-range GPA may reduce chances at top universities.")
            else:
                risks.append("Low GPA will require exceptional SOP and early applications.")
        except:
            pass
    else:
        risks.append("GPA not provided yet.")

    # 📝 Exams
    if profile.ielts_status != "completed":
        actions.append("Complete IELTS / TOEFL exam")
    if profile.gre_status != "completed":
        actions.append("Evaluate if GRE is required for your target universities")

    # ✍️ SOP
    if profile.sop_status == "not_started":
        actions.append("Start drafting Statement of Purpose (SOP)")
    elif profile.sop_status == "draft":
        actions.append("Improve SOP with university-specific alignment")

    # 🧭 Stage-based reasoning
    stage_map = {
        "ONBOARDING": "You are still building your academic profile.",
        "DISCOVERY": "You are exploring universities that match your profile.",
        "FINALIZATION": "You are close to finalizing your university choice.",
        "APPLICATION": "You should focus fully on applications and documentation."
    }

    insights.append(stage_map.get(stage, "You are progressing steadily."))

    # 🏁 Final response
    return (
        "AI Counsellor Insight\n\n"
        "📊 Strengths & Observations:\n"
        + "\n".join(f"- {i}" for i in insights)
        + ("\n\n⚠️ Risks:\n" + "\n".join(f"- {r}" for r in risks) if risks else "")
        + "\n\n✅ Recommended Next Actions:\n"
        + "\n".join(f"• {a}" for a in actions[:3])
    )

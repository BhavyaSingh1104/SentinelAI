def explain_attack(row):

    reasons = []

    if row["country"] != "India":
        reasons.append("🌍 Login from unusual country")

    if row["device"] == "Unknown Device":
        reasons.append("💻 Unknown device detected")

    if row["login_status"] == "Failed":
        reasons.append("🔑 Multiple failed login attempts")

    if row["session_duration"] < 5:
        reasons.append("⏱ Very short session")

    sensitive = [
        "Finance DB",
        "Production Server",
        "Source Code",
        "Payroll"
    ]

    if row["resource"] in sensitive:
        reasons.append(f"📂 Accessed sensitive resource ({row['resource']})")

    if row["label"] == "Lateral Movement":
        reasons.append("➡ Attempted cross-department resource access")

    if len(reasons) == 0:
        reasons.append("Normal Behaviour")

    return reasons
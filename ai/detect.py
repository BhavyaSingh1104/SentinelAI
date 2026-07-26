from explain import calculate_risk
import pandas as pd
import joblib

model = joblib.load("model.pkl")
encoders = joblib.load("encoders.pkl")
df = pd.read_csv("cyber_logs.csv")

features = [
    "entity_id",
    "department",
    "country",
    "device",
    "resource",
    "session_duration",
    "login_status"
]
for col in encoders:
    df[col] = encoders[col].transform(df[col])

X = df[features]
prediction = model.predict(X)

df["prediction"] = prediction
for col in encoders:
    df[col] = encoders[col].inverse_transform(df[col])
alerts = df[df["prediction"] == -1]

print("=" * 60)
print("TOTAL ALERTS FOUND :", len(alerts))
print("=" * 60)
for _, row in alerts.head(10).iterrows():

    score, severity, reasons = calculate_risk(row)

    print("=" * 70)

    print("🚨 SECURITY ALERT")

    print()

    print("User :", row["entity_id"])

    print("Department :", row["department"])

    print("Country :", row["country"])

    print("Device :", row["device"])

    print("Resource :", row["resource"])

    print("Session Duration :", row["session_duration"])

    print("Login Status :", row["login_status"])

    print()

    print("Risk Score :", score, "/100")

    print("Severity :", severity)

    print()

    print("Reasons :")

    if reasons:
        for reason in reasons:
            print("✔", reason)
    else:
        print("✔ Behavioural anomaly detected by AI model")

    print()

    print("Recommendation :")

    if severity == "CRITICAL":
        print("- Lock account immediately")
        print("- Notify SOC Team")
        print("- Require MFA")

    elif severity == "HIGH":
        print("- Investigate user")
        print("- Monitor activity")

    elif severity == "MEDIUM":
        print("- Review logs")
        print("- Continue monitoring")

    else:
        print("- No immediate action")

    print("=" * 70)
    print()
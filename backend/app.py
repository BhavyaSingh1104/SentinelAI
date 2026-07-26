from fastapi import FastAPI
import pandas as pd
import os
import sys

# Allow importing from the project root
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ai.explain import explain_attack

app = FastAPI(title="SentinelAI API")

# Load dataset using an absolute path
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_PATH = os.path.join(BASE_DIR, "cyber_logs.csv")

df = pd.read_csv(DATA_PATH)
attacks = df[df["label"] != "Normal"]


@app.get("/")
def home():
    return {"message": "SentinelAI API is running 🚀"}


@app.get("/dashboard")
def dashboard():

    attack_rate = len(attacks) / len(df) * 100

    if attack_rate < 2:
        threat = "LOW"
    elif attack_rate < 5:
        threat = "MEDIUM"
    elif attack_rate < 8:
        threat = "HIGH"
    else:
        threat = "CRITICAL"

    return {
        "total_logs": len(df),
        "users": df["entity_id"].nunique(),
        "attacks": len(attacks),
        "risk_score": min(round(attack_rate * 20), 100),
        "threat": threat
    }


@app.get("/alerts")
def alerts():

    latest = attacks.sort_values(
        "timestamp",
        ascending=False
    )

    return latest.head(20).to_dict(orient="records")


@app.get("/logs")
def logs():

    return df.to_dict(orient="records")


@app.get("/user/{user_id}")
def user(user_id: str):

    user_logs = df[df["entity_id"] == user_id]
    user_alerts = user_logs[user_logs["label"] != "Normal"]

    return {
        "user": user_id,
        "total_logs": len(user_logs),
        "alerts": len(user_alerts),
        "history": user_logs.to_dict(orient="records")
    }


@app.get("/explain/{index}")
def explain(index: int):

    row = attacks.iloc[index]

    return {
        "attack": row["label"],
        "user": row["entity_id"],
        "reasons": explain_attack(row)
    }
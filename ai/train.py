import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import IsolationForest
import joblib

df = pd.read_csv("cyber_logs.csv")
train_df = df[df["label"] == "Normal"].copy()
encoders = {}

categorical = [
    "entity_id",
    "department",
    "country",
    "device",
    "resource",
    "login_status"
]

for col in categorical:
    le = LabelEncoder()

    le.fit(df[col])

    train_df[col] = le.transform(train_df[col])
    df[col] = le.transform(df[col])

    encoders[col] = le
features = [
    "entity_id",
    "department",
    "country",
    "device",
    "resource",
    "session_duration",
    "login_status"
]

X_train = train_df[features]
model = IsolationForest(
    contamination=0.02,
    n_estimators=150,
    random_state=42
)
model.fit(X_train)
joblib.dump(model, "model.pkl")
joblib.dump(encoders, "encoders.pkl")

print("✅ Model trained successfully!")
print(f"Training Samples : {len(X_train)}")
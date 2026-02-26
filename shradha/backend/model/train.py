"""
train.py — Train and save the Linear Regression model.

Run this once before starting the Flask server:
    python model/train.py

Requires: ucimlrepo, pandas, scikit-learn, joblib
    pip install ucimlrepo pandas scikit-learn joblib
"""

import os
import pickle
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import LabelEncoder

# ── Load dataset ──────────────────────────────────────────────
# Option 1: Download automatically via ucimlrepo
try:
    from ucimlrepo import fetch_ucirepo
    dataset = fetch_ucirepo(id=320)
    df = dataset.data.features
    df["G3"] = dataset.data.targets["G3"]
except Exception:
    # Option 2: Load from local CSV (place student-mat.csv in model/)
    csv_path = os.path.join(os.path.dirname(__file__), "student-mat.csv")
    df = pd.read_csv(csv_path, sep=";")

# ── Feature engineering ───────────────────────────────────────
# Encode binary categorical columns
binary_cols = ["school","sex","address","famsize","Pstatus",
               "schoolsup","famsup","paid","activities","nursery",
               "higher","internet","romantic"]

le = LabelEncoder()
for col in binary_cols:
    if col in df.columns:
        df[col] = le.fit_transform(df[col].astype(str))

# Normalise G3 (0–20) → (0–100) for consistency with the UI
df["G3_norm"] = df["G3"] * 5

# Map study time (1=<2hrs, 2=2–5, 3=5–10, 4=>10) to approximate hours
studytime_map = {1: 2, 2: 5, 3: 8, 4: 14}
if "studytime" in df.columns:
    df["study_hours"] = df["studytime"].map(studytime_map)

# Use absences as a proxy for attendance (invert: 100 - capped absences)
if "absences" in df.columns:
    df["attendance"] = 100 - df["absences"].clip(0, 100)

# Previous grade average from G1 and G2 (normalised)
if "G1" in df.columns and "G2" in df.columns:
    df["prev_grade"] = ((df["G1"] + df["G2"]) / 2) * 5

# ── Select features ───────────────────────────────────────────
FEATURES = [
    "study_hours",
    "attendance",
    "failures",
    "prev_grade",
    "famsup",
    "internet",
    "freetime",
    "health",
    "goout",
]

TARGET = "G3_norm"

df = df.dropna(subset=FEATURES + [TARGET])

X = df[FEATURES]
y = df[TARGET]

# ── Train ─────────────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

# ── Evaluate ──────────────────────────────────────────────────
y_pred = model.predict(X_test)
rmse = mean_squared_error(y_test, y_pred, squared=False)
r2   = r2_score(y_test, y_pred)

print(f"RMSE : {rmse:.2f}")
print(f"R²   : {r2:.4f}")
print("\nCoefficients:")
for feat, coef in zip(FEATURES, model.coef_):
    print(f"  {feat:20s}  {coef:+.4f}")

# ── Save model ────────────────────────────────────────────────
out_path = os.path.join(os.path.dirname(__file__), "model.pkl")
with open(out_path, "wb") as f:
    pickle.dump(model, f)

print(f"\nModel saved to {out_path}")

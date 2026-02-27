import pickle
import os
import numpy as np

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")

# Load trained model if it exists, otherwise use formula fallback
try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    USE_MODEL = True
except FileNotFoundError:
    model = None
    USE_MODEL = False


def predict_grade(data: dict) -> dict:
    """
    Predicts final grade and returns score, grade letter, impacts, and recommendation.

    Expected keys in data:
        study_hours   (0–40)
        attendance    (0–100)
        past_failures (0–4)
        prev_grade    (0–100)
        family_support (1–4, optional, default 2)
        internet      (0 or 1, optional, default 1)
        free_time     (1–5, optional, default 3)
        health        (1–5, optional, default 4)
        goout         (1–5, optional, default 3)
    """
    study    = float(data.get("study_hours", 10))
    attend   = float(data.get("attendance", 75))
    failures = float(data.get("past_failures", 0))
    prev     = float(data.get("prev_grade", 60))
    famsup   = float(data.get("family_support", 2))
    internet = float(data.get("internet", 1))
    freetime = float(data.get("free_time", 3))
    health   = float(data.get("health", 4))
    goout    = float(data.get("goout", 3))

    if USE_MODEL:
        features = np.array([[study, attend, failures, prev,
                               famsup, internet, freetime, health, goout]])
        score = float(model.predict(features)[0])
        score = max(0, min(100, round(score)))
    else:
        # Fallback: weighted linear formula matching training coefficients
        score = (0.4 * prev
                 + 0.3 * (study / 40 * 100)
                 + 0.2 * attend
                 - 8.0 * failures
                 + 1.5 * famsup
                 + 2.0 * internet
                 - 1.0 * goout
                 + 5.0)
        score = max(0, min(100, round(score)))

    # Grade letter
    if score >= 85:
        grade, grade_msg = "A", "Outstanding — you are in the top tier."
    elif score >= 70:
        grade, grade_msg = "B", "Good performance. Keep the momentum going."
    elif score >= 55:
        grade, grade_msg = "C", "Average — consistent effort will move you up."
    else:
        grade, grade_msg = "D", "Below average — small daily improvements add up."

    # Feature impacts
    impacts = {
        "study_hours": "Strong positive" if study >= 20 else "Moderate" if study >= 10 else "Weak",
        "attendance":  "Strong positive" if attend >= 80 else "Moderate" if attend >= 60 else "Low — affects score",
        "past_failures": "None" if failures == 0 else f"Moderate (−8 pts)" if failures == 1 else f"Significant (−{int(failures*8)} pts)",
        "prev_grade":  "Strong" if prev >= 70 else "Moderate" if prev >= 50 else "Low",
    }

    # Recommendation
    if score >= 85:
        recommendation = "Maintain current habits. Consider revising weak subjects to secure distinction."
    elif score >= 70:
        recommendation = "Adding 2–3 study hours per week could move you into the A range based on model weights."
    elif score >= 55:
        recommendation = "Attendance and consistent revision carry the highest coefficient in this model. Target 80%+ in both."
    else:
        recommendation = "Start with one focused hour per day. Attendance recovery alone accounts for roughly 20% of the predicted score."

    return {
        "score": score,
        "grade": grade,
        "grade_message": grade_msg,
        "impacts": impacts,
        "recommendation": recommendation,
    }

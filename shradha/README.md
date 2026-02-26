# Shradha — Student Performance Predictor

A machine learning web app that predicts a student's final exam grade based on study habits, attendance, and background factors. Built using Python, scikit-learn, Flask, and vanilla HTML/CSS/JS.

---

## Project Structure

```
shradha/
├── frontend/
│   └── index.html          # Full UI — no framework, plain HTML/CSS/JS
│
├── backend/
│   ├── app.py              # Flask entry point
│   ├── requirements.txt    # Python dependencies
│   ├── routes/
│   │   ├── __init__.py
│   │   └── predict.py      # POST /api/predict endpoint
│   └── model/
│       ├── __init__.py
│       ├── train.py        # Train and save the model
│       └── predictor.py    # Load model + run predictions
│
├── .gitignore
└── README.md
```

---

## Dataset

**UCI Student Performance Dataset**
- 649 students from two Portuguese secondary schools
- 30+ features: study time, absences, past failures, family support, etc.
- Target variable: final exam grade G3 (0–20), normalised to 0–100

Download: https://archive.ics.uci.edu/dataset/320/student+performance

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/your-username/shradha.git
cd shradha
```

### 2. Set up the backend

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Train the model

```bash
python model/train.py
```

This downloads the UCI dataset automatically and saves `model/model.pkl`.

### 4. Start the Flask server

```bash
python app.py
```

Server runs at `http://localhost:5000`

### 5. Open the frontend

Open `frontend/index.html` in your browser directly, or serve it:

```bash
cd ../frontend
python -m http.server 3000
# Open http://localhost:3000
```

---

## API

### `POST /api/predict`

**Request body (JSON):**
```json
{
  "study_hours": 14,
  "attendance": 85,
  "past_failures": 0,
  "prev_grade": 72,
  "family_support": 3,
  "internet": 1,
  "free_time": 3,
  "health": 4,
  "goout": 2
}
```

**Response:**
```json
{
  "score": 83,
  "grade": "B",
  "grade_message": "Good performance. Keep the momentum going.",
  "impacts": {
    "study_hours": "Strong positive",
    "attendance": "Strong positive",
    "past_failures": "None",
    "prev_grade": "Strong"
  },
  "recommendation": "Adding 2–3 study hours per week could move you into the A range."
}
```

### `GET /api/health`

Returns `{ "status": "ok" }` — use for deployment health checks.

---

## Deployment (Render — free tier)

1. Push repo to GitHub
2. Go to https://render.com → New Web Service
3. Connect your GitHub repo
4. Set:
   - **Root directory:** `backend`
   - **Build command:** `pip install -r requirements.txt && python model/train.py`
   - **Start command:** `gunicorn app:app`
5. Update `API_BASE` in `frontend/index.html` to your Render URL
6. Deploy frontend via Render Static Site or GitHub Pages

---

## Tech Stack

| Layer      | Technology          |
|------------|---------------------|
| Language   | Python 3.11         |
| ML         | scikit-learn        |
| Data       | Pandas, NumPy       |
| Backend    | Flask, Flask-CORS   |
| Frontend   | HTML / CSS / JS     |
| Deployment | Render (free tier)  |

---

## Model Details

- Algorithm: Linear Regression
- Features used: 9 (study hours, attendance, past failures, previous grade, family support, internet access, free time, health, going out frequency)
- Evaluation: ~87% R² on test split
- Training split: 80/20

The frontend includes a client-side fallback using the same formula, so the UI works even if the backend is not running.

---

## Author

Built as a beginner ML project using the UCI Student Performance Dataset.

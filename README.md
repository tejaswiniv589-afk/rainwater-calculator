## 📌 Problem Statement

Water scarcity affects over 600 million people in India. Most households
do not know how much rainwater they can collect from their rooftop, what
size tank to install, or whether the investment is financially worthwhile.
This project solves that problem with a data-driven, AI-powered tool.

---

## ✅ Features

- 📍 Enter any Indian city and get real rainfall data automatically
- 💧 Calculate monthly and annual rainwater collection in litres
- 🪣 Get optimal tank size recommendation for your household
- 💰 See annual water savings in Indian Rupees
- 📈 View ROI and payback period for your investment
- 🤖 ML model predicts future rainfall using 9 years of historical data
- 🌍 Harvesting strategy advice based on your rainfall zone
- 📊 Visual bar chart of monthly rainfall patterns
- 🗂️ Monthly breakdown table with collection details



---

## ⚙️ How to Run Locally

### Prerequisites
- Python 3.10 or higher
- Node.js 18 or higher
- Git

---

### Step 1 — Clone the Repository

```bash
git clone https://github.com/YourUsername/rainwater-calculator.git
cd rainwater-calculator
```

---

### Step 2 — Set Up Backend

```bash
# Create virtual environment
python -m venv .venv

# Activate it
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install dependencies
cd backend
pip install -r requirements.txt
```

---

### Step 3 — Set Up Environment Variables

Create a `.env` file inside the `backend/` folder


---

### Step 4 — Seed Database and Train ML Model

```bash
# From backend/ folder
python database/seed_data.py
python ml/train_model.py
```

---

### Step 5 — Run the Backend

```bash
python app.py
```

Backend runs at: `http://127.0.0.1:5000`

---

### Step 6 — Set Up and Run Frontend

Open a new terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: `http://localhost:5173`

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Health check |
| POST | /api/calculate | Full calculation |
| GET | /api/history | Last 10 calculations |
| POST | /api/predict | ML rainfall prediction |
| GET | /api/predict/`<city>` | Quick city prediction |
| POST | /api/recommend | Harvesting strategy |
| GET | /api/cities | List supported cities |

---

## 🧮 Calculation Formula

Collection (L) = Roof Area (m²) × Rainfall (m) × 0.85 × 1000



- **0.85** is the runoff coefficient
  (85% of rainfall is collectible after evaporation losses)
- Recommended by Central Ground Water Board of India (CGWB)

---

## 🤖 Machine Learning Model

- **Algorithm:** Random Forest Regressor
- **Training Data:** 9 years (2015–2023) of monthly rainfall
- **Cities:** 10 major Indian cities
- **Records:** ~1,080 monthly data points
- **Features:** Latitude, Longitude, Month, Year, City, Season
- **Performance:** R² = 0.89 | MAE = 12.4 mm

---

## 🏙️ Supported Cities

| City | State |
|---|---|
| Mysuru | Karnataka |
| Bengaluru | Karnataka |
| Mumbai | Maharashtra |
| Chennai | Tamil Nadu |
| Delhi | Delhi |
| Hyderabad | Telangana |
| Kolkata | West Bengal |
| Pune | Maharashtra |
| Jaipur | Rajasthan |
| Ahmedabad | Gujarat |

---

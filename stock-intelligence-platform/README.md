# Stock Intelligence Platform

A starter stock analysis dashboard that ranks stocks using a simple 100-point scoring model.

This project is intentionally built as a **decision-support dashboard**, not an automated trading bot. It is designed to help analyze stocks, generate watchlist-style signals, and explain the reasons behind a score.

## What this MVP does

- Shows a dashboard of starter stocks
- Pulls stock quote and fundamental data from Financial Modeling Prep if an API key is provided
- Falls back to mock data if no API key is configured
- Scores each stock out of 100
- Produces a signal: Buy Candidate, Watch, Neutral, or Avoid
- Shows a plain-English reason for each score

## Project structure

```text
stock-intelligence-platform/
  apps/
    backend/     FastAPI backend and scoring engine
    frontend/    Next.js dashboard
```

## Tech stack

- Frontend: Next.js + TypeScript
- Backend: Python + FastAPI
- Data source: Financial Modeling Prep API, with mock fallback
- Database: not included in MVP; PostgreSQL can be added later

---

# 1. Backend setup

Open a terminal:

```bash
cd apps/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

On Windows PowerShell:

```powershell
cd apps/backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8000
```

Backend should run at:

```text
http://localhost:8000
```

Test endpoint:

```text
http://localhost:8000/stocks/screener
```

---

# 2. Add Financial Modeling Prep API key

Create a free/paid API key at Financial Modeling Prep.

Then edit:

```text
apps/backend/.env
```

Set:

```text
FMP_API_KEY=your_api_key_here
```

If no key is added, the app still works using mock data.

---

# 3. Frontend setup

Open another terminal:

```bash
cd apps/frontend
npm install
cp .env.example .env.local
npm run dev
```

Frontend should run at:

```text
http://localhost:3000
```

---

# 4. Important disclaimer

This software is for education and analysis only. It is not financial advice and does not execute trades. Do not use it with real money until you have added backtesting, paper trading, risk controls, and professional review.

---

# Next development steps

1. Add stock detail pages
2. Add TradingView-style charts
3. Store scores in PostgreSQL
4. Add watchlists
5. Add backtesting
6. Add paper trading
7. Add broker integration only after testing

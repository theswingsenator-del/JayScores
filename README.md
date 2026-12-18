# JayScores

![Lint & Build](https://github.com/theswingsenator-del/JayScores/actions/workflows/ci.yml/badge.svg)

Statistical match prediction using Dixon-Coles Poisson model. Predicts soccer match outcomes (Win/Draw/Loss %, scorelines, Over/Under 2.5, Both Teams to Score) with daily model refitting.

**Disclaimer:** For educational and research purposes. Not betting advice. Use predictions at your own risk.

**Tech:** FastAPI, SQLAlchemy, Alembic, Dixon-Coles, Next.js, React Three Fiber, Tailwind CSS

## Features

- Dixon-Coles Poisson regression for soccer prediction
- Daily model refit with exponential time decay (180-day half-life)
- Live in-play updates locked at minute 70
- Leagues: EPL, La Liga, FIFA World Cup
- Basketball ratings board (team-rating model, `backend/app/basketball.py`)
- 3D visualization of prediction probabilities
- Real-time model accuracy tracking

## Setup

```bash
# Backend
cd backend
export API_FOOTBALL_KEY="your_key"
export ADMIN_TOKEN="your_token"
pip install -r requirements.txt
python -m alembic upgrade head
python seed.py
python test_engine.py   # model sanity tests
python -m uvicorn app.main:app --port 8010

# Frontend  
cd frontend
npm install
npm run dev  # http://localhost:3000
```

## Configuration

| Variable | Purpose |
|----------|---------|
| `API_FOOTBALL_KEY` | api-sports.io key. Without it the app still starts, but data pulls fail. |
| `ADMIN_TOKEN` | Sent as `X-Admin-Token` to `/admin/*`. If unset, all admin endpoints refuse every request. |
| `DATABASE_URL` | Postgres in production; defaults to a local SQLite file (`backend/jayscores.db`, git-ignored). |
| `LEAGUE_IDS` | Comma-separated API-Football league ids (default `39,140,1`). |

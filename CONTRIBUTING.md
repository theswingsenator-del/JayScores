# Contributing

Thanks for taking a look. JayScores is a split project: a FastAPI backend that fits a Dixon-Coles Poisson model (and a lightweight basketball rating model), and a Next.js frontend that renders the prediction boards.

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
export API_FOOTBALL_KEY=your_key    # optional — data pulls fail without it
export ADMIN_TOKEN=your_token       # optional — admin endpoints refuse all without it
python -m alembic upgrade head
python seed.py
python test_engine.py               # model sanity checks
python -m uvicorn app.main:app --port 8010

# Frontend
cd frontend
npm install
npm run dev
```

## Before you open a pull request

- Backend: `python test_engine.py` and `python -m py_compile app/*.py`
- Frontend: `npm run build`

Keep the diff focused.

## Commit messages

Imperative mood, short subject, body that explains *why* when it isn't obvious.

## Reporting security issues

See [`SECURITY.md`](SECURITY.md).

## A note on data

The free API-Football plan has strict daily limits. The scheduler already respects them; if you're adding a new data pull, batch it and check `backend/app/api_client.py` for the existing quota handling before adding a loop that could burn the daily cap.

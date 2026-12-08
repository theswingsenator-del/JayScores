# Security Policy

## Reporting a vulnerability

- Open a private security advisory: [Report a vulnerability](https://github.com/theswingsenator-del/JayScores/security/advisories/new)

Please include a clear description, reproduction steps, and the affected endpoint or file if you can.

## Areas of particular interest

- Admin endpoints under `/admin/*` (football) and `/basketball/admin/*` — they are gated by `X-Admin-Token`; a missing server token refuses every request
- The FastAPI CORS/auth configuration in `backend/app/main.py`
- Any code path that touches the API-Football key or admin token

## Out of scope

- Denial of service and brute-force login attempts
- Social engineering
- Issues that require physical access to a user's device

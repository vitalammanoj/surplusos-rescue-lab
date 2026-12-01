# Architecture steering

- Build a modular monolith for the hackathon: React client + FastAPI/Python API + PostgreSQL/Supabase.
- Keep policy evaluation pure and deterministic in `backend/app/policy.py`.
- Keep optimization separate in `backend/app/optimizer.py`.
- Keep external model calls behind an adapter. No API key may be sent to the browser.
- Validate all external input with Pydantic.
- Prefer explicit status enums and reason codes over free-text-only status.
- Keep a deterministic demo fallback when external model or routing APIs are unavailable.
- Do not add microservices, native mobile apps, ML forecasting or full multi-stop VRP to the MVP.

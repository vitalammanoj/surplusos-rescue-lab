# SurplusOS Backend – first vertical slice

This is the first implementation slice: evidence capture models, a conservative policy checklist, a capacity/time-aware allocation planner, a demo hash-chain ledger, and repeatable demo endpoints.

## Important limitations

- This is a hackathon prototype, not a production food-safety system, legal opinion, or certification tool.
- The policy pack maps selected requirements from the FSSAI Recovery and Distribution of Surplus Food Regulations, 2019. Have a qualified food-safety/legal reviewer validate any real pilot.
- Numeric time/temperature thresholds are intentionally not hard-coded as universal legal limits. FSSAI's IFSA guidance contains operational recommendations for particular handling contexts; those need a separately reviewed, category-specific profile.
- The in-memory store and ledger reset when the process restarts. Replace them with PostgreSQL transactions and controlled access before a pilot.
- The MVP optimizer intentionally limits each vehicle to one pickup/drop-off trip per planning batch. It is not a full multi-stop vehicle-routing solver.
- If OR-Tools is installed, the API uses CP-SAT. Without OR-Tools it uses a deterministic greedy fallback and reports that fact in the response.
- Demo locations and all demo records are simulated. They are not actual NGOs, donors, deliveries, or impact claims.

## Run on Windows PowerShell

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

If OR-Tools installation is unavailable, install the minimal requirements to run the API and greedy fallback:

```powershell
python -m pip install -r requirements-minimal.txt
```

API documentation: http://127.0.0.1:8000/docs
Health check: http://127.0.0.1:8000/health

## Demo endpoints

- `GET /api/demo/normal`
- `GET /api/demo/missing_evidence`
- `GET /api/demo/unsafe_declared`
- `GET /api/demo/urgent`
- `POST /api/demo/plan/normal`
- `POST /api/demo/plan/missing_evidence`
- `POST /api/demo/plan/unsafe_declared`
- `POST /api/demo/plan/urgent`
- `POST /api/demo/reset/normal`
- `GET /api/ledger`
- `GET /api/ledger/verify`

## Run tests

```powershell
cd backend
python -m pytest -q
```

## Next coding milestones

1. Replace in-memory state with Supabase/PostgreSQL and persist policy evaluations.
2. Add the React donor and dispatcher interfaces.
3. Add Gemini structured extraction as a draft-only endpoint; require donor confirmation.
4. Add an administrator review flow and recipient/vehicle CRUD.
5. Add a reviewed, versioned policy pack with clause references and regression fixtures.
6. Add CP-SAT property-based tests (supply, demand, capacity, time-window, and hard-gate invariants).
7. Add a real route-time provider behind an adapter and keep deterministic fallback data for demos.

Additional endpoints:
- `GET /api/lots/{lot_id}/receipt` – draft evidence + policy evaluation + related event history
- `POST /api/schedule2/draft` – Schedule-II-aligned draft record, with missing fields identified

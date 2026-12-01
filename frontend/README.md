# SurplusOS frontend – The Pass

Initial React/Vite dashboard connected to the backend demo endpoints. It demonstrates normal, missing-evidence, unsafe-declaration and urgent scenarios.

## Run

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```

The API should be running at `http://127.0.0.1:8000` first. Set `VITE_API_BASE_URL` in `.env` if it runs elsewhere.

## Current limitations

- This is a demo dispatch dashboard, not the complete donor/recipient/volunteer experience.
- Scenario buttons call simulated backend data.
- The displayed travel time is the backend Haversine approximation, not a road-routing ETA.
- No authentication or real user data is implemented.
- The UI uses no map yet; map integration should come after the core flow is stable.

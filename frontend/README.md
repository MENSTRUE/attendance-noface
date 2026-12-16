# Frontend — Attendance NoFace (React + TypeScript + Tailwind)

Single-page dashboard connected to FastAPI `/api/health`, `/api/count`, `/api/logs`, and `/api/logs/csv`.

## Build & Dev
```bash
cd frontend
npm install
npm run dev      # Dev server on http://localhost:5173 (proxies /api -> 127.0.0.1:8000)
npm run build    # Outputs static bundle to frontend/dist served automatically by FastAPI
```

# Frontend — React + TypeScript + Tailwind Dashboard

Interactive web dashboard connected directly to the FastAPI backend (`/api/health`, `/api/count`, `/api/logs`, `/api/logs/csv`).

## Architecture & State Flow
- `src/types/attendance.ts`: TypeScript interfaces matching backend Pydantic schemas.
- `src/services/api.ts`: Fetch client for health checks, multipart image submission, and session logs.
- `src/hooks/useAttendance.ts`: Custom React hook managing backend health status, loading/error states, inference results, and session history.
- `src/components/`: Modular UI components (`Navbar.tsx`, `MetricsOverview.tsx`, `UploadPanel.tsx`, `PreviewCanvas.tsx`, `AttendanceTable.tsx`).
- `src/pages/DashboardPage.tsx`: Main layout combining benchmark KPIs, upload controls, annotated preview canvas, and CSV export table.

## Setup, Dev & Production Build
```powershell
Set-Location frontend
npm install
npm run dev      # Starts Vite dev server on http://localhost:5173 (proxies /api -> 127.0.0.1:8000)
npm run build    # Compiles TypeScript and outputs bundle to frontend/dist/
```

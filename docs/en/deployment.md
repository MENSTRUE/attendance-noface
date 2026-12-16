# Deployment Guidance

## 1. Environment Variables (`.env.example`)
Copy `.env.example` to `.env` and adjust as needed:
- `API_HOST=127.0.0.1` (`0.0.0.0` when binding to a campus LAN interface)
- `API_PORT=8000`
- `MODEL_PATH=models/attendance_noface.onnx`
- `DEFAULT_CONF_THRESH=0.30`
- `DEFAULT_IOU_THRESH=0.50`
- `CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173,http://127.0.0.1:8000`

## 2. Single-Process Deployment (FastAPI Serving Static Frontend)
```powershell
# 1. Build React production bundle into frontend/dist/
Set-Location frontend
npm install
npm run build
Set-Location ..

# 2. Start FastAPI (automatically mounts frontend/dist on '/')
$env:PYTHONPATH = "$PWDackend"
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 3. Production Readiness Checklist
- [x] Runs purely on CPU via `CPUExecutionProvider` (no CUDA runtime required).
- [x] Uploaded frames are decoded in RAM and never written to disk.
- [x] Input thresholds (`conf_thresh`, `iou_thresh`) are strictly validated (`HTTP 422`).
- [ ] Add reverse-proxy authentication (e.g., Nginx + Basic Auth / OAuth2) before exposing port `8000` beyond localhost.

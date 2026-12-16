# Backend — FastAPI & ONNX Runtime Inference Service

Modular Python backend serving `models/attendance_noface.onnx` over CPU (`CPUExecutionProvider`) with stateless RAM image decoding, 30% head privacy blur, and CSV attendance export.

## Architecture & Modules
- `app/main.py`: FastAPI application factory, CORS middleware, API router mounting, and optional static serving of `frontend/dist/`.
- `app/core/config.py`: Environment-driven configuration (`MODEL_PATH`, `DEFAULT_CONF_THRESH=0.30`, `DEFAULT_IOU_THRESH=0.50`, `CORS_ORIGINS`).
- `app/schemas/attendance.py`: Pydantic v2 contracts (`HealthResponse`, `CountResponse`, `DetectionBox`, `AttendanceLogEntry`).
- `app/inference/onnx_detector.py`: `OnnxAttendanceDetector` implementing `640x640` letterbox preprocessing, ONNX inference, OpenCV NMS, and `GaussianBlur` privacy masking.
- `app/services/attendance_service.py`: In-memory session log store (`max 100` entries), CSV serializer, and report reader.
- `app/api/routes/attendance.py`: REST endpoints (`/api/health`, `/api/metrics`, `/api/count`, `/api/logs`, `/api/logs/csv`).
- `tests/test_api.py`: `pytest` integration tests covering health checks, threshold validation (`HTTP 422`), ONNX inference, and CSV export.

## Setup, Run & Test
```powershell
pip install -r backendequirements.txt
pytest backend	ests -v
$env:PYTHONPATH = "$PWDackend"
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

# Backend — Attendance NoFace (FastAPI + ONNX Runtime)

Modular inference backend serving `models/attendance_noface.onnx` over CPU (`CPUExecutionProvider`) with automatic 30% top-region Gaussian privacy blur and zero facial biometric storage.

## Module Layout
- `app/core/config.py`: Environment configuration and artifact paths.
- `app/schemas/attendance.py`: Pydantic v2 request/response contracts.
- `app/inference/onnx_detector.py`: Letterbox `640x640` preprocessing, ONNX Runtime inference, NMS, and head privacy blur.
- `app/services/attendance_service.py`: In-memory anonymous attendance log and CSV export.
- `app/api/routes/attendance.py`: REST endpoints (`/api/health`, `/api/metrics`, `/api/count`, `/api/logs`, `/api/logs/csv`).
- `tests/test_api.py`: Automated pytest suite for health, validation, ONNX inference, and CSV export.

## Run & Test
```bash
cd backend
pip install -r requirements.txt
pytest tests -v
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

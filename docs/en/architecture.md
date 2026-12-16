# System Architecture & API Contracts

## 1. Component Overview
1. **Frontend (`frontend/src/`):** React 18 + TypeScript + Tailwind CSS single-page dashboard (`UploadPanel`, `PreviewCanvas`, `AttendanceTable`, `MetricsOverview`).
2. **Backend API (`backend/app/`):** Modular FastAPI service:
   - `core/config.py`: Environment-driven model paths, default thresholds, and CORS settings.
   - `inference/onnx_detector.py`: Stateless `OnnxAttendanceDetector` executing `640x640` letterbox preprocessing, `onnxruntime` CPU inference, OpenCV NMS, and 30% top-region Gaussian blur.
   - `services/attendance_service.py`: In-memory session log store (`max 100` entries) and CSV exporter.
   - `api/routes/attendance.py`: Validated REST endpoints backed by Pydantic v2 schemas.

## 2. REST API Contracts
- **`GET /api/health`** -> `200 OK`:
  ```json
  {
    "status": "ok",
    "model_loaded": true,
    "model_path": "attendance_noface.onnx",
    "privacy_mode": "anonymous_headcount_no_face_recognition",
    "biometrics_stored": false
  }
  ```
- **`POST /api/count`** (`multipart/form-data`: `file`, `room_name`, `conf_thresh` `[0.05..0.95]`, `iou_thresh` `[0.10..0.95]`, `privacy_blur` `bool`) -> `200 OK`:
  Returns `headcount`, `density_band`, `privacy_blur_applied`, `biometrics_stored: false`, `latency_ms`, `detections` (`x1, y1, x2, y2, confidence`), `annotated_image_b64`, and updated `logs`.
- **`GET /api/logs/csv`** -> `200 OK` (`text/csv`): Downloads `attendance_noface_log.csv`.

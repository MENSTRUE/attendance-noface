# Arsitektur Sistem & Kontrak API

## 1. Komponen Utama
1. **Frontend (`frontend/src/`):** Single-Page Application berbasis React 18 + TypeScript + Tailwind CSS (`UploadPanel`, `PreviewCanvas`, `AttendanceTable`, `MetricsOverview`).
2. **Backend API (`backend/app/`):** Layanan FastAPI modular:
   - `core/config.py`: Memuat konfigurasi path model dan threshold dari environment variables.
   - `inference/onnx_detector.py`: Singleton `OnnxAttendanceDetector` yang menjalankan letterbox `640x640`, sesi `onnxruntime` CPU, NMS OpenCV, dan *30% top-region Gaussian blur*.
   - `services/attendance_service.py`: Pengelola log kehadiran anonim dalam RAM (maks 100 baris sesi) dan generator ekspor CSV.
   - `api/routes/attendance.py`: Endpoint REST tervalidasi dengan skema Pydantic v2.

## 2. Kontrak Endpoint REST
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
  Mengembalikan `headcount`, `density_band`, `privacy_blur_applied`, `biometrics_stored: false`, `latency_ms`, `detections` (`x1, y1, x2, y2, confidence`), `annotated_image_b64`, dan daftar `logs`.
- **`GET /api/logs/csv`** -> `200 OK` (`text/csv`): Mengunduh berkas `attendance_noface_log.csv`.

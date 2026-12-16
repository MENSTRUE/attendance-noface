# AGENTS.md — Operational Rules for Coding Agents (Day 61: Attendance NoFace)

## 1. Source of Truth
- **Experiment & Metrics:** `reports/test_metrics.json`, `reports/validation_comparison.csv`, `reports/dataset_audit.json`, `reports/leakage_audit.json`.
- **Model Artifacts:** `models/attendance_noface.onnx` (exported from champion `yolov8n_finetuned`), `models/yolov8n_finetuned.pt`, `models/model_metadata.json`.
- **Training Pipeline:** `notebooks/day61_attendance_noface.ipynb`.

## 2. Fixed Repository Structure
Do NOT rename, remove, or flatten top-level directories (`notebooks/`, `models/`, `reports/`, `assets/`, `backend/`, `frontend/`, `docs/`, `scripts/`). Never create a `datasets/` folder inside the repo.

## 3. Engineering & Privacy Guardrails
- **Zero Biometrics:** Never add face recognition, facial landmark identity matching, or persistent storage of unblurred face crops.
- **No Fabricated Claims:** Never alter reported validation/test metrics or generate synthetic screenshots claiming to be live app captures.
- **Verification Before Completion:** Any backend/inference change must pass `pytest backend/tests` and `python scripts/verify_repo.py`.

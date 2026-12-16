# AGENTS.md — Engineering & Documentation Rules (Day 61: Attendance NoFace)

## 1. Project Context & Objectives
**Attendance NoFace** (Day 61 of *100 Days of Projects*) is a privacy-preserving crowd and classroom headcount application built on a CrowdHuman fine-tuned **YOLOv8n** detector exported to **ONNX (`opset=17`)**, served by a modular **FastAPI** backend and **React + TypeScript** frontend.

## 2. Source-of-Truth Priority
1. `reports/test_metrics.json`, `reports/validation_comparison.csv`, `reports/dataset_audit.json`, `reports/leakage_audit.json`, `reports/onnx_validation.json`, and `reports/artifact_manifest.json` (authoritative numbers and checksums).
2. `models/attendance_noface.onnx`, `models/yolov8n_finetuned.pt`, and `models/model_metadata.json` (authoritative model artifacts).
3. `notebooks/day61_attendance_noface.ipynb` (authoritative training and evaluation lineage).
4. `backend/` and `frontend/` source code (authoritative application behavior).

## 3. Existing Repository Structure & Filesystem Invariants
- Never rename, delete, or flatten top-level directories: `notebooks/`, `models/`, `reports/`, `assets/`, `backend/`, `frontend/`, `docs/`, `scripts/`.
- Never create a `datasets/` folder inside the repository.
- Keep `docs/id/` and `docs/en/` synchronized with equal technical depth.

## 4. Before–Now–Next
- **Before:** Zero-shot COCO `yolov8n.pt` yielded `Val Count MAE = 3.183` (`Within ±2 = 56.3%`).
- **Now:** Fine-tuned `yolov8n_finetuned` achieves `Test Count MAE = 0.791` (`95% CI: 0.677–0.924`), `mAP50 = 0.9562`, and `Within ±2 = 90.6%`, deployed via ONNX CPU with 30% top-region Gaussian privacy blur and verified live in browser (`assets/screenshots/Screenshot 2026-12-16 215416.png`).
- **Next:** Implement ROI polygon masking, batch multi-room upload, and dense-crowd threshold calibration.

## 5. Dataset Handling, Model Integrity & Leakage Prevention
- Never retrain or overwrite `models/attendance_noface.onnx` without regenerating `reports/onnx_validation.json` and `reports/artifact_manifest.json`.
- Maintain strict MD5 deduplication and validation-only model selection if experiments are rerun.
- Keep `datacluster_crowd_hd_3k` excluded from supervised training unless unified bounding-box annotations are formally audited.

## 6. Security, Privacy & Scientific Integrity
- **Zero Biometrics:** Never add face recognition, facial embedding extraction, or persistent storage of uploaded raw frames.
- **Honest Claims:** Distinguish validated vs held-out metrics, prototype vs production readiness, and implemented vs planned features. Never fabricate numbers or synthetic screenshots.

## 7. Backend & Frontend Standards
- **Backend (`backend/AGENTS.md`):** Keep `OnnxAttendanceDetector` stateless, preserve `/api/*` response schemas, and run `pytest backend/tests -v` after changes.
- **Frontend (`frontend/AGENTS.md`):** Route all predictions through `/api/*`, handle loading/error/empty states explicitly, and avoid storing images in browser storage.

## 8. Definition of Done & Change Checklist
- [ ] All relative links and image paths in `README.md` and `docs/` resolve to existing files.
- [ ] Metrics match `reports/*.json` and `reports/*.csv` exactly.
- [ ] `pytest backend/tests -v` passes.
- [ ] Both `docs/id/` and `docs/en/` reflect any architectural or metric change.

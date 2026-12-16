# English Technical Documentation — Day 61: Attendance NoFace

Welcome to the complete technical documentation for **Attendance NoFace** (`https://github.com/MENSTRUE/attendance-noface.git`). All numbers, metrics, and specifications in these documents directly reflect verified artifacts in `reports/` and `models/`.

## Documentation Index
1. [Dataset Provenance & Audit (`dataset_provenance.md`)](dataset_provenance.md) — Original CrowdHuman & Kaggle links, versioning, licensing, 2,500-image audit statistics, and retrieval steps.
2. [Methodology & Preprocessing (`methodology.md`)](methodology.md) — Single-class `0: person` consolidation, `640x640` letterbox preprocessing, YOLOv8n/YOLO11n architectures, and 30% head privacy blur.
3. [Experiment Design & Benchmarks (`experiments.md`)](experiments.md) — Kaggle `Tesla T4` training setup, zero-shot baseline vs fine-tuning comparison, and champion selection logic.
4. [Model Card (`model_card.md`)](model_card.md) — Intended use, ONNX input/output contract, SHA-256 checksums, metrics, and ethical/privacy safeguards.
5. [Held-Out Evaluation & Error Analysis (`evaluation.md`)](evaluation.md) — Final evaluation on 350 held-out test images (`MAE = 0.791`, `mAP50 = 0.9562`), 95% confidence intervals, and density-band breakdown.
6. [System Architecture & API Contracts (`architecture.md`)](architecture.md) — FastAPI + ONNX Runtime + React data flow diagram and REST API specifications.
7. [Reproducibility, Backup & Disaster Recovery (`reproducibility.md`)](reproducibility.md) — Zero-retraining inference setup, SHA-256 checksum verification, backup strategy, and disaster recovery runbook.
8. [Deployment Guidance (`deployment.md`)](deployment.md) — Environment variables, single-process static + API serving, and deployment readiness checklist.
9. [Limitations & Claim Boundaries (`limitations.md`)](limitations.md) — Technical limitations, undercounting bias, and verified vs unverified claim boundaries.
10. [Troubleshooting (`troubleshooting.md`)](troubleshooting.md) — Common issues and verified fixes for backend startup, local verification scripts, ports, and threshold tuning.

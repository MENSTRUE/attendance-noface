# Notebooks — Day 61: Attendance NoFace

## Contents
- `day61_attendance_noface.ipynb`: Complete reproducible Kaggle experiment notebook (12 cells: 6 Markdown + 6 Code).

## Execution Pipeline & Lineage
1. **Environment & Seed (`seed = 42`):** Configures PyTorch, NumPy, Python hash seed, and records hardware specs (`Tesla T4 15 GB`, Python `3.13.16`, PyTorch `2.11.0+cu130`) into `reports/experiment_config.json`.
2. **Dataset Discovery & Audit:** Scans `/kaggle/input/datasets/wafabila/day-61-dataset/day61_attendance_noface/crowdhuman_yolo_15k` (`30.000` paired image-label files), validates normalized YOLO boxes `[0, 1]`, consolidates labels to single class `0: person`, audits `datacluster_crowd_hd_3k` (`100` unlabeled images) separately, and samples `2.500` MD5-unique images.
3. **Stratified Split:** Splits clean data by `density_band` into `1.800` train, `350` val, and `350` test (`reports/split_manifest.csv`, `reports/leakage_audit.json`).
4. **Benchmark & Validation Selection:** Compares `baseline_yolov8n_zeroshot` (`Val MAE = 3.183`), `yolov8n_finetuned` (`Val MAE = 0.780`, `mAP50 = 0.9618`), and `yolo11n_finetuned` (`Val MAE = 0.911`, `mAP50 = 0.9572`), locking `yolov8n_finetuned` as champion.
5. **Held-Out Test & ONNX Export:** Evaluates champion once on `test` (`Count MAE = 0.791`, `mAP50 = 0.9562`), exports `models/attendance_noface.onnx` (`opset=17`), validates with `onnx.checker` and `onnxruntime` CPU (`101.6 ms`), and generates `reports/artifact_manifest.json`.

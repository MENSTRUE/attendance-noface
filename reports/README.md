# Reports — Experimental Evidence & Audit Lineage

Every file in `reports/` was exported directly from `notebooks/day61_attendance_noface.ipynb`:

- `experiment_config.json`: Hyperparameters (`seed=42`, `imgsz=640`, `epochs=12`, `conf_thresh=0.30`, `iou_thresh=0.50`) and Kaggle `Tesla T4` environment metadata.
- `dataset_audit.json` & `auxiliary_sources_audit.json`: Quantitative audit of `crowdhuman_yolo_15k` (`30.000` discovered pairs, `2.500` clean samples, mean count `6.87`) and separate exclusion record for `datacluster_crowd_hd_3k` (`100` unlabeled images).
- `split_manifest.csv`, `split_summary.csv`, `leakage_audit.json`: Per-image MD5 hashes, split assignments (`1.800` train / `350` val / `350` test), and zero-overlap verification.
- `validation_comparison.csv` & `validation_selection.json`: Benchmark table across `baseline_yolov8n_zeroshot`, `yolo11n_finetuned`, and `yolov8n_finetuned`.
- `test_metrics.json`, `test_per_image_counts.csv`, `test_by_density_band.csv`: Final held-out test metrics (`Count MAE = 0.791`, `95% CI: 0.677-0.924`, `mAP50 = 0.9562`) and density breakdown.
- `onnx_validation.json` & `artifact_manifest.json`: ONNX graph check, CPU latency (`101.6 ms`), and SHA-256 checksums for all exported files.

# Model Card — Attendance NoFace (`yolov8n_finetuned` ONNX)
- **Task:** Single-class person detection (`0: person`) for anonymous crowd and classroom headcounting.
- **Training Data:** `2,500` MD5-deduplicated images from `crowdhuman_yolo_15k` (`1,800` train / `350` val / `350` test).
- **Held-Out Test Metrics (`n=350`):** Count MAE `0.791` (`95% CI: 0.677–0.924`), `mAP50 = 0.9562`, `mAP50-95 = 0.874`, `Within ±2 = 90.6%`.
- **Limitations:** Single-frame estimator without multi-camera Re-ID; higher count variance on dense crowds (`16+` people, MAE `1.400`).

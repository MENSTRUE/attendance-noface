# Day 61 — Attendance NoFace: Privacy-Preserving Crowd & Classroom Counting

## 1. Project Overview
**Attendance NoFace** is an end-to-end computer vision and full-stack web application that estimates classroom, lecture hall, and event attendance without facial recognition or biometric identity storage. Built as Day 61 of the **100 Days of Projects** portfolio, it combines a CrowdHuman fine-tuned **YOLOv8n** detector exported to **ONNX (`opset=17`)** with a modular **FastAPI** inference backend and **React + TypeScript** dashboard.

## 2. Problem Statement
Conventional automated attendance systems rely on facial recognition, capturing and storing sensitive biometric templates that raise privacy, consent, and regulatory risks. Meanwhile, manual headcounting in crowded classrooms is slow and error-prone. Organizations need an anonymous headcount solution that measures room occupancy accurately while obscuring facial details.

## 3. Objectives and Scope
- Train and benchmark single-class person detectors (`0: person`) on crowded scenes (`CrowdHuman`) to minimize image-level **Count MAE** and maximize **Within-±2 Persons Accuracy**.
- Select the champion model strictly on validation data, evaluate once on a held-out test set, and export to CPU-ready ONNX.
- Deliver a working local FastAPI + React application that applies a **30% top-region Gaussian privacy blur** on detected person boxes and exports anonymous attendance logs to CSV.

## 4. Before–Now–Next
- **Before:** Pretrained COCO `yolov8n.pt` zero-shot baseline struggled with overlapping seated/standing crowds (`Val Count MAE = 3.183`, `Within ±2 = 56.3%`).
- **Now:** Fine-tuned `yolov8n_finetuned` achieves `Test Count MAE = 0.791` (`95% CI: 0.677–0.924`), `mAP50 = 0.9562`, and `Within ±2 = 90.6%`, deployed via `models/attendance_noface.onnx` (`12.16 MB`, `101.6 ms` CPU).
- **Next:** Add optional ROI polygon masking for fixed lecture hall seating zones and multi-frame temporal smoothing for webcam streams.

## 5. Dataset Sources and Provenance
- **Primary Supervised Corpus:** `crowdhuman_yolo_15k` (`30,000` images and `15,000` YOLO `.txt` annotation files discovered under `/kaggle/input/datasets/wafabila/day-61-dataset/day61_attendance_noface`).
- **Auxiliary Unlabeled Audit Corpus:** `datacluster_crowd_hd_3k` (`100` HD crowd images without unified YOLO labels; audited separately in `reports/auxiliary_sources_audit.json` and excluded from supervised training).

## 6. Dataset Audit
- **Sampled & Verified Pool:** `2,500` clean images (`0` corrupt files, `0` exact MD5 duplicates removed).
- **Target Density Statistics:** Mean `6.87` persons/image, median `6` persons/image, max `20` persons/image.
- **Density Bands:** `medium_6_15` (`1,502` images), `small_1_5` (`966` images), `large_16_plus` (`32` images).

## 7. Label / Class Definitions
- **Class `0` (`person`):** Unified bounding box representation (`xc, yc, w, h` normalized to `[0, 1]`) for anonymous headcount estimation. Original multi-part CrowdHuman annotations were consolidated into class `0` so each individual is counted once.

## 8. Data Split
Stratified split (`seed = 42`) by `density_band`:
- **Train:** `1,800` images (`small_1_5`: `696`, `medium_6_15`: `1,082`, `large_16_plus`: `22`)
- **Validation:** `350` images (`small_1_5`: `135`, `medium_6_15`: `210`, `large_16_plus`: `5`)
- **Test (Held-Out):** `350` images (`small_1_5`: `135`, `medium_6_15`: `210`, `large_16_plus`: `5`)

## 9. Leakage Prevention and Limitations
- **Prevention:** Exact binary MD5 hashing verified zero duplicate images across `train`, `val`, and `test` (`reports/leakage_audit.json`). Validation selection was locked before touching the test split.
- **Limitations:** CrowdHuman images are single-frame snapshots; near-duplicate burst frames from identical camera angles are not clustered by perceptual hash.

## 10. Methodology and Model Architecture
- **Preprocessing:** `640x640` letterbox resize (`114` RGB padding), NCHW `float32` scaling (`[0, 1]`).
- **Candidate Architectures:**
  1. `baseline_yolov8n_zeroshot`: Pretrained COCO `yolov8n.pt` filtered to class `0` (`person`).
  2. `yolov8n_finetuned`: YOLOv8n (`3.13M` fused params, `8.6 GFLOPs`) fine-tuned for 12 epochs (`AdamW`, `imgsz=640`, `batch=16`).
  3. `yolo11n_finetuned`: YOLO11n (`2.60M` fused params, `6.4 GFLOPs`) fine-tuned under identical settings.
- **Privacy Post-Processing:** Top 30% bounding box height blurred via `cv2.GaussianBlur` prior to display.

## 11. Experiment Design
- Fixed `seed = 42`, `conf_thresh = 0.30`, `iou_thresh = 0.50`, evaluated on Kaggle `Tesla T4` GPU.
- Primary selection metric: **Validation Count MAE** (lower is better), supported by **Count RMSE**, **Within-±2 Persons Accuracy**, and **mAP50**.

## 12. Champion Selection Logic
| Model | Fine-Tuned | Val Count MAE | Val Count RMSE | Val R² | Val Within ±2 | Val mAP50 | Val mAP50-95 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline_yolov8n_zeroshot` | No | 3.183 | 4.740 | -0.722 | 56.3% | — | — |
| `yolo11n_finetuned` | Yes | 0.911 | 1.863 | 0.734 | 86.9% | 0.9572 | 0.8715 |
| **`yolov8n_finetuned` (Champion)** | **Yes** | **0.780** | **1.541** | **0.818** | **91.7%** | **0.9618** | **0.8846** |

## 13. Held-Out Metrics
Evaluated once on `test` (`n = 350` images, `2,421` ground-truth person instances):
- **Test Count MAE:** **`0.791`** (`95% Bootstrap CI: 0.677–0.924`)
- **Test mAP50:** **`0.9562`** · **Test mAP50-95:** **`0.874`**
- **Test Precision / Recall:** **`0.945`** / **`0.876`**
- **Within ±2 Persons Accuracy:** **`90.6%`**

### Per-Density-Band Breakdown (`Test Set`)
| Density Band | Images (`n`) | Mean True Count | Count MAE | Signed Bias (`Pred - True`) | Within ±2 Accuracy |
|---|---:|---:|---:|---:|---:|
| `small_1_5` | 135 | 3.444 | 0.630 | -0.200 | 94.8% |
| `medium_6_15` | 210 | 8.905 | 0.881 | -0.567 | 88.1% |
| `large_16_plus` | 5 | 17.200 | 1.400 | -1.400 | 80.0% |

## 14. Results Interpretation
Domain fine-tuning reduces Count MAE by **75.5%** compared to the zero-shot COCO baseline (`3.183 -> 0.780` on validation). On small classrooms (`1–5` people), predictions fall within ±2 persons **94.8%** of the time. A slight negative signed bias (`-0.20` to `-1.40`) indicates minor undercounting when individuals are heavily occluded in dense crowds.

## 15. Known Limitations
- Small sample size in `large_16_plus` (`n = 5` test images) widens uncertainty for dense auditorium scenes.
- Top-30% bounding box blur is a heuristic approximation for head location and may not cover faces when individuals are bent over or reclining.
- Single-frame inference does not deduplicate people entering/exiting across video frames.

## 16. Claim Boundaries
- **Implemented & Verified:** Single-frame anonymous person detection and headcounting on CrowdHuman, ONNX CPU export (`101.6 ms` median latency), FastAPI inference API, and React UI.
- **Not Claimed:** Facial recognition, individual student identification, multi-camera re-identification, or production-hardened RTSP CCTV streaming.

## 17. Repository Structure
```text
attendance-noface/
├── README.md
├── AGENTS.md
├── LICENSE
├── .gitignore
├── .env.example
├── notebooks/
│   ├── README.md
│   └── day61_attendance_noface.ipynb
├── models/
│   ├── README.md
│   ├── attendance_noface.onnx
│   ├── yolov8n_finetuned.pt
│   └── model_metadata.json
├── reports/
│   ├── README.md
│   └── (*.json, *.csv)
├── assets/
│   ├── README.md
│   ├── plots/
│   ├── examples/
│   ├── screenshots/
│   └── diagrams/
├── backend/
│   ├── README.md
│   ├── AGENTS.md
│   ├── requirements.txt
│   ├── app/
│   └── tests/
├── frontend/
│   ├── README.md
│   ├── AGENTS.md
│   ├── package.json
│   └── src/
├── docs/
│   ├── README.md
│   ├── id/
│   └── en/
└── scripts/
    ├── README.md
    └── verify_repo.py
```

## 18. Requirements and Setup
- Python `3.10+`, Node.js `18+` (optional if running API-only).
```bash
pip install -r backend/requirements.txt
```

## 19. How to Run
```bash
# 1. Start FastAPI ONNX backend
uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload

# 2. (Optional) Run React frontend dev server
cd frontend && npm install && npm run dev
```

## 20. Reproducibility
All splits, sampling, and training hyperparameters are locked with `seed = 42` in `notebooks/day61_attendance_noface.ipynb` and `reports/experiment_config.json`. SHA-256 hashes of all exported artifacts are recorded in `reports/artifact_manifest.json`.

## 21. Testing and Validation
```bash
python scripts/verify_repo.py
pytest backend/tests -v
```

## 22. Deployment Guidance
For edge or classroom server deployment, build the static React bundle (`cd frontend && npm run build`) so FastAPI serves both `/` and `/api/*` from a single container or process using `CPUExecutionProvider`.

## 23. Security and Privacy
- Uploaded images are decoded in RAM (`io.BytesIO`), processed locally by ONNX Runtime, and never written to disk.
- No facial embeddings or personal identifiers are extracted or logged.

## 24. Troubleshooting
- **`ONNX model not found`:** Ensure `models/attendance_noface.onnx` (`12.16 MB`) is present.
- **Slow first request:** `onnxruntime.InferenceSession` initializes lazily on the first `/api/count` call (~200 ms warm-up), after which median inference is ~101.6 ms.

## 25. FAQ
- **Does this identify who is in the room?** No. It only detects `person` bounding boxes and blurs the upper 30% region.
- **Can I adjust detection sensitivity?** Yes, via `conf_thresh` (`0.15–0.75`) and `iou_thresh` (`0.20–0.80`) in the UI or API form fields.

## 26. Roadmap
- [ ] Add multi-zone seating occupancy breakdown via user-drawn polygons.
- [ ] Add batch folder upload for multi-room campus audits.

## 27. License and Attribution
- Code licensed under **MIT License** (`LICENSE`).
- Model backbone based on Ultralytics YOLOv8n fine-tuned on CrowdHuman annotations.

## 28. References
1. Shao, S., et al. (2018). *CrowdHuman: A Benchmark for Detecting Human in a Crowd*. arXiv:1805.00123.
2. Jocher, G., et al. (2023). *Ultralytics YOLOv8*.

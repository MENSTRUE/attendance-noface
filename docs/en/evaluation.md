# Held-Out Evaluation & Error Analysis

## 1. Evaluation Protocol
Final evaluation was executed once on the **Held-Out Test split (`n = 350` images, `2,421` ground-truth person instances)** after locking `yolov8n_finetuned` on validation (`conf_thresh = 0.30`, `iou_thresh = 0.50`).

## 2. Global Held-Out Metrics (`reports/test_metrics.json`)
- **Test Count MAE:** **`0.791`** (`95% Bootstrap CI: 0.677 – 0.924`, computed over 500 bootstrap resamples with `seed = 42`).
- **Test Count RMSE:** **`1.528`**
- **Test Count $R^2$:** **`0.823`**
- **Within-±2 Persons Accuracy:** **`90.6%`** (`317 / 350` images within $\le 2$ persons of ground truth).
- **Object-Level Metrics:** `mAP50 = 0.9562`, `mAP50-95 = 0.8740`, `Box Precision = 0.945`, `Box Recall = 0.876`.

## 3. Breakdown by Crowd Density Band (`reports/test_by_density_band.csv`)
| Density Band | Images (`n`) | Mean True Count | Count MAE | Signed Bias (`Pred - True`) | Within-±2 Accuracy |
|---|---:|---:|---:|---:|---:|
| `small_1_5` | 135 | 3.444 | 0.630 | -0.200 | 94.8% |
| `medium_6_15` | 210 | 8.905 | 0.881 | -0.567 | 88.1% |
| `large_16_plus` | 5 | 17.200 | 1.400 | -1.400 | 80.0% |

## 4. Error Analysis & Live Inference Verification
- **Minor Undercounting Bias:** Every density band exhibits a slight negative signed bias (`-0.200` to `-1.400`), indicating that heavily occluded individuals in back rows occasionally fall below `conf_thresh = 0.30`, while high precision (`0.945`) keeps false positives rare.
- **Live Lecture Hall Verification (`assets/screenshots/Screenshot 2026-12-16 215416.png`):** Testing the local web UI on a real lecture hall photograph detected **`16 Attendees`** (`large_16_plus`) in **`33.96 ms`** with 30% head privacy blur active across all boxes.

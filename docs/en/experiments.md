# Experiment Design & Benchmarks

## 1. Execution Environment
Recorded in `reports/experiment_config.json`:
- **Hardware:** Kaggle NVIDIA `Tesla T4` (`15 GB` VRAM), `4` vCPUs.
- **Software:** Python `3.13.16`, PyTorch `2.11.0+cu130`, Ultralytics `8.4.240`, OpenCV `4.14.0`, NumPy `2.1.3`.

## 2. Evaluated Candidates
1. **`baseline_yolov8n_zeroshot`:** Pretrained COCO `yolov8n.pt` evaluated zero-shot with predictions filtered to COCO class `0` (`person`).
2. **`yolov8n_finetuned`:** Fine-tuned `yolov8n.pt` for 12 epochs (`AdamW`, `lr0=0.002`, `imgsz=640`, `batch=16`).
3. **`yolo11n_finetuned`:** Fine-tuned `yolo11n.pt` (`2,597,051` fused params, `6.4 GFLOPs`) under identical training settings.

## 3. Validation Benchmark Results (`n = 350`)
| Model | Fine-Tuned | Val Count MAE | Val Count RMSE | Val $R^2$ | Val Within ±2 | Val mAP50 | Val mAP50-95 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline_yolov8n_zeroshot` | No | 3.183 | 4.740 | -0.722 | 56.3% | — | — |
| `yolo11n_finetuned` | Yes | 0.911 | 1.863 | 0.734 | 86.9% | 0.9572 | 0.8715 |
| **`yolov8n_finetuned` (Champion)** | **Yes** | **0.780** | **1.541** | **0.818** | **91.7%** | **0.9618** | **0.8846** |

## 4. Champion Selection Rationale
`yolov8n_finetuned` was locked as champion (`reports/validation_selection.json`) by achieving the lowest **Validation Count MAE (`0.780`)**, outperforming `yolo11n_finetuned` (`0.911`) by `0.131` persons/image and improving upon the zero-shot baseline (`3.183`) by **75.5%**, while also leading in `Val mAP50` (`0.9618`).

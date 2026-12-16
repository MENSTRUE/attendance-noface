# Desain & Hasil Eksperimen

## 1. Lingkungan Eksekusi
Tercatat pada `reports/experiment_config.json`:
- **Perangkat Keras:** Kaggle NVIDIA `Tesla T4` (`15 GB` VRAM), `4` vCPU.
- **Perangkat Lunak:** Python `3.13.16`, PyTorch `2.11.0+cu130`, Ultralytics `8.4.240`, OpenCV `4.14.0`, NumPy `2.1.3`.

## 2. Kandidat Model yang Dibandingkan
1. **`baseline_yolov8n_zeroshot`:** Bobot COCO `yolov8n.pt` tanpa pelatihan ulang, difilter ke indeks kelas `0` (`person`).
2. **`yolov8n_finetuned`:** Fine-tuning `yolov8n.pt` selama 12 epoch (`AdamW`, `lr0=0.002`, `imgsz=640`, `batch=16`).
3. **`yolo11n_finetuned`:** Fine-tuning `yolo11n.pt` (`2.597.051` parameter, `6,4 GFLOPs`) dengan konfigurasi identik.

## 3. Hasil Perbandingan pada Split Validation (`n = 350`)
| Model | Fine-Tuned | Val Count MAE | Val Count RMSE | Val $R^2$ | Val Within ±2 | Val mAP50 | Val mAP50-95 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline_yolov8n_zeroshot` | Tidak | 3,183 | 4,740 | -0,722 | 56,3% | — | — |
| `yolo11n_finetuned` | Ya | 0,911 | 1,863 | 0,734 | 86,9% | 0,9572 | 0,8715 |
| **`yolov8n_finetuned` (Champion)** | **Ya** | **0,780** | **1,541** | **0,818** | **91,7%** | **0,9618** | **0,8846** |

## 4. Alasan Pemilihan Champion
`yolov8n_finetuned` dipilih sebagai champion (`reports/validation_selection.json`) karena mencapai **Validation Count MAE terendah (`0,780`)**, mengungguli `yolo11n_finetuned` (`0,911`) sebesar `0,131` orang per gambar dan mengungguli baseline zero-shot (`3,183`) sebesar **75,5%**, sekaligus mencatatkan `Val mAP50` tertinggi (`0,9618`).

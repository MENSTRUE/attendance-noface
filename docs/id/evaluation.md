# Evaluasi Held-Out Test & Analisis Galat

## 1. Protokol Evaluasi
Evaluasi akhir dijalankan satu kali pada split **Held-Out Test (`n = 350` gambar, `2.421` instans ground-truth)** setelah model champion `yolov8n_finetuned` dikunci di validasi (`conf_thresh = 0.30`, `iou_thresh = 0.50`).

## 2. Metrik Global (`reports/test_metrics.json`)
- **Test Count MAE:** **`0,791`** (`95% Bootstrap CI: 0,677 – 0,924`, dihitung dari 500 resamples bootstrap dengan `seed = 42`).
- **Test Count RMSE:** **`1,528`**
- **Test Count $R^2$:** **`0,823`**
- **Within-±2 Persons Accuracy:** **`90,6%`** (`317` dari `350` gambar memiliki galat absolut $\le 2$ orang).
- **Object-Level Metrics:** `mAP50 = 0,9562`, `mAP50-95 = 0,8740`, `Box Precision = 0,945`, `Box Recall = 0,876`.

## 3. Breakdown Berdasarkan Kepadatan Kerumunan (`reports/test_by_density_band.csv`)
| Density Band | Jumlah Gambar (`n`) | Rata-Rata Orang Asli | Count MAE | Signed Bias (`Pred - True`) | Within-±2 Accuracy |
|---|---:|---:|---:|---:|---:|
| `small_1_5` | 135 | 3,444 | 0,630 | -0,200 | 94,8% |
| `medium_6_15` | 210 | 8,905 | 0,881 | -0,567 | 88,1% |
| `large_16_plus` | 5 | 17,200 | 1,400 | -1,400 | 80,0% |

## 4. Analisis Galat & Pengujian Langsung
- **Bias Undercounting Ringan:** Seluruh pita kepadatan menunjukkan *signed bias* negatif (`-0,200` hingga `-1,400`). Hal ini terjadi karena oklusi berat pada kerumunan padat menyebabkan beberapa individu di baris belakang tidak melampaui ambang kepercayaan `0,30`.
- **Verifikasi Pada Foto Ruang Kuliah Nyata (`assets/screenshots/Screenshot 2026-12-16 215416.png`):** Pengujian antarmuka web lokal pada foto dewan kuliah menghasilkan deteksi **`16 Attendees`** (`large_16_plus`) dengan latensi **`33,96 ms`** dan pemburaman kepala aktif pada seluruh kotak deteksi.

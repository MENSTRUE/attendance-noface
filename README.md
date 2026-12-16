# Day 61 — Attendance NoFace: Privacy-Preserving Crowd & Classroom Counting

[![Series](https://img.shields.io/badge/100%20Days%20of%20Projects-Day%2061-06b6d4)](#1-project-title-dan-identitas-proyek)
[![Model](https://img.shields.io/badge/Champion-YOLOv8n%20ONNX%20(Opset%2017)-10b981)](#20-model-architecture)
[![Test MAE](https://img.shields.io/badge/Held--Out%20Test%20MAE-0.791%20persons-3b82f6)](#25-final-held-out-test-metrics)
[![Privacy](https://img.shields.io/badge/Biometrics-Zero%20Face%20IDs-f59e0b)](#38-security-privacy-dan-data-handling)
[![Docs](https://img.shields.io/badge/Docs-Bahasa%20Indonesia%20%7C%20English-8b5cf6)](#45-references-dan-additional-documentation)

> **Navigasi Dokumentasi Lengkap:** [Dokumentasi Bahasa Indonesia (`docs/id/README.md`)](docs/id/README.md) · [English Documentation (`docs/en/README.md`)](docs/en/README.md) · [Panduan Coding Agent (`AGENTS.md`)](AGENTS.md)

---

## 1. Project Title dan Identitas Proyek

- **Nama Proyek:** Attendance NoFace — Privacy-Preserving Crowd & Classroom Counting
- **Seri:** 100 Days of Projects (Day 61)
- **Repository GitHub:** `https://github.com/MENSTRUE/attendance-noface.git`
- **Tugas Utama:** Estimasi jumlah hadirin (*anonymous headcount*) berbasis deteksi objek satu kelas (`0: person`) pada gambar ruang kelas, ruang kuliah, dan kerumunan tanpa pengenalan wajah (*no facial recognition*) maupun penyimpanan identitas biometrik.
- **Artefak Inferensi Utama:** `models/attendance_noface.onnx` (ONNX opset 17, `12,16 MB` / `12.447,5 KB`, diekspor dari checkpoint pemenang validasi `models/yolov8n_finetuned.pt`).

## 2. Professional Overview

**Attendance NoFace** adalah sistem *computer vision* dan aplikasi web *full-stack* ujung-ke-ujung (*end-to-end*) untuk menghitung okupansi ruangan dan kehadiran peserta secara anonim. Sistem ini melatih dan membandingkan detektor objek ringan berbasis **Ultralytics YOLO** pada dataset kerumunan **CrowdHuman** (`crowdhuman_yolo_15k`), mengunci model pemenang berdasarkan metrik validasi (*Count MAE*), memvalidasinya sekali pada *held-out test set*, mengekspornya ke **ONNX Runtime CPU**, serta menyajikannya melalui backend modular **FastAPI** dan antarmuka **React + TypeScript + Tailwind CSS** yang secara otomatis memburamkan 30% bagian atas setiap kotak deteksi (*Gaussian head privacy blur*).

## 3. Executive Summary

- **Masalah:** Absensi berbasis *face recognition* mengumpulkan templat biometrik sensitif yang berisiko terhadap privasi, sedangkan penghitungan manual di ruang kuliah padat lambat dan rawan galat.
- **Solusi:** Detektor orang kelas tunggal (`yolov8n_finetuned`) yang dijalankan secara lokal di CPU melalui ONNX Runtime dengan pemrosesan gambar di RAM dan *30% top-region Gaussian blur*.
- **Hasil Kunci Held-Out Test (`n = 350` gambar, `2.421` instans orang):**
  - **Test Count MAE:** **`0,791`** (*95% Bootstrap CI:* `0,677–0,924`), turun **75,5%** dari baseline zero-shot COCO (`Val MAE = 3,183`).
  - **Test Object Detection:** **`mAP50 = 0,9562`**, **`mAP50-95 = 0,874`**, **Precision = `0,945`**, **Recall = `0,876`**.
  - **Akurasi Toleransi (`Within ±2 Persons`):** **`90,6%`** secara keseluruhan (`94,8%` pada ruangan kecil `1–5` orang).
  - **Kinerja Aplikasi Lokal Terverifikasi:** Model ONNX (`12,16 MB`) berjalan pada median latensi **`101,6 ms`** di CPU Kaggle Xeon dan **`33,4–62,38 ms`** pada pengujian aplikasi web lokal (`FastAPI + React`).

## 4. Real-World Problem Statement

Institusi pendidikan, penyelenggara seminar, dan pengelola fasilitas kampus membutuhkan data jumlah kehadiran (*headcount*) untuk evaluasi okupansi kelas, perencanaan kapasitas, dan audit kegiatan. Pendekatan *face recognition* membutuhkan pendaftaran wajah individu, menyimpan data biometrik sensitif, dan menimbulkan risiko kepatuhan privasi (seperti prinsip minimisasi data pada regulasi perlindungan data pribadi). **Attendance NoFace** menjawab kebutuhan ini dengan menghitung *berapa banyak orang yang hadir* tanpa pernah mengekstrak *siapa orang tersebut*.

## 5. Target Users dan Use Cases

- **Dosen & Staf Akademik:** Mencatat jumlah mahasiswa hadir di ruang kuliah atau laboratorium secara cepat dari satu foto ruangan dan mengekspornya ke CSV.
- **Panitia Seminar & Acara Kampus:** Memantau okupansi aula atau sesi paralel tanpa memindai wajah peserta.
- **Tim Riset & Praktisi Edge AI:** Mempelajari alur *reproducible object-detection-to-ONNX* bebas kebocoran data dengan kontrak API teruji.

## 6. Objectives dan Research Questions

1. **RQ1 (Domain Fine-Tuning):** Seberapa besar penurunan *Count MAE* pada skenario kerumunan setelah melakukan *fine-tuning* detektor ringan (`YOLOv8n` dan `YOLO11n`) pada anotasi CrowdHuman dibandingkan model *pretrained* COCO zero-shot?
2. **RQ2 (Density Robustness):** Bagaimana distribusi galat penghitungan dan bias bertanda (*signed bias*) pada tingkat kepadatan rendah (`1–5`), sedang (`6–15`), dan padat (`16+` orang)?
3. **RQ3 (Deployment Parity):** Apakah ekspor ONNX (`opset=17`) dapat mempertahankan struktur graf valid (`onnx.checker`) dan berjalan deterministik di CPU dalam aplikasi FastAPI + React tanpa penyimpanan biometrik?

## 7. Scope dan Non-Goals

- **Dalam Cakupan (*In-Scope*):**
  - Deteksi orang satu kelas (`0: person`) dan penghitungan jumlah hadirin per *frame* gambar statis (`JPG`, `PNG`, `WEBP`).
  - Pemburaman otomatis 30% bagian atas kotak deteksi (*Gaussian blur*) sebelum pratinjau dikirim ke pengguna.
  - Pencatatan log kehadiran anonim dalam memori sesi dan ekspor CSV.
- **Di Luar Cakupan (*Non-Goals*):**
  - Pengenalan identitas individu (*face recognition*), pencocokan daftar nama mahasiswa, atau pelacakan lintas-kamera (*multi-camera Re-ID*).
  - Deduplikasi lintas-*frame* pada aliran video CCTV RTSP berkelanjutan.

## 8. Before–Now–Next

- **Before (Baseline Awal):** Menggunakan `yolov8n.pt` *pretrained* COCO secara *zero-shot* (difilter ke kelas `0: person`) pada *validation set* (`n = 350`). Model menghasilkan `Count MAE = 3,183`, `Count RMSE = 4,740`, `R² = -0,722`, dan `Within ±2 = 56,3%` karena banyak orang yang duduk berdekatan atau terhalang sebagian gagal terdeteksi.
- **Now (Implementasi Terverifikasi):** Melakukan *fine-tuning* `yolov8n_finetuned` selama 12 epoch pada `1.800` gambar latih CrowdHuman bersih, mencapai `Val Count MAE = 0,780` (`mAP50 = 0,9618`) dan `Test Count MAE = 0,791` (`mAP50 = 0,9562`, `Within ±2 = 90,6%`). Model diekspor ke `models/attendance_noface.onnx`, diintegrasikan ke backend FastAPI (`4/4` tes `pytest` lulus) dan frontend React, serta teruji langsung pada foto ruang kuliah nyata (`16 Attendees` dalam `33,96 ms`).
- **Next (Prioritas Pengembangan Berikutnya):** Menambahkan masker poligon zona duduk (*ROI polygon masking*), dukungan unggah *batch* multi-ruangan, serta kalibrasi kepercayaan (*confidence calibration*) untuk kerumunan padat `16+` orang.

## 9. Current Implementation Status

| Komponen | Status | Bukti Terverifikasi |
|---|---|---|
| Pipeline Eksperimen Kaggle | **Implemented & Verified** | `notebooks/day61_attendance_noface.ipynb`, `reports/test_metrics.json`, `reports/artifact_manifest.json` |
| Model Champion ONNX | **Implemented & Verified** | `models/attendance_noface.onnx` (`12,16 MB`, `reports/onnx_validation.json` `passed: true`) |
| Backend FastAPI + ONNX CPU | **Implemented & Verified** | `backend/app/main.py`, `pytest backend/tests -v` (`4 passed in 0.88s`) |
| Frontend React + TypeScript | **Implemented & Verified** | `frontend/src/pages/DashboardPage.tsx`, `npm run build` sukses, teruji di `http://localhost:5173` |
| Bukti Screenshot Aplikasi Live | **Implemented & Verified** | `assets/screenshots/Screenshot 2026-12-16 215416.png` |
| Dokumentasi Bilingual (`docs/id` & `docs/en`) | **Implemented & Verified** | Seluruh 11 berkas di `docs/id/` dan 11 berkas di `docs/en/` |
| Dukungan Stream CCTV RTSP Live | **Planned (Belum Diimplementasikan)** | Tercatat pada Bagian 41 (*Roadmap*) |

## 10. Key Features dan Feature Maturity

- **Anonymous Single-Frame Headcounting (`Production-Prototype Ready`):** Mengubah gambar ruangan menjadi jumlah hadirin dan pita kepadatan (`small_1_5`, `medium_6_15`, `large_16_plus`) menggunakan ONNX Runtime CPU.
- **30% Top-Region Head Privacy Blur (`Verified`):** Menerapkan `cv2.GaussianBlur` pada 30% tinggi teratas setiap kotak deteksi sebelum gambar di-encode ke Base64 JPEG.
- **Interactive Threshold Tuning (`Verified`):** Slider `Confidence Threshold` (`0,15–0,75`) dan `NMS IoU Threshold` (`0,20–0,80`) di UI React yang diteruskan langsung ke endpoint `POST /api/count`.
- **Stateless RAM Processing & CSV Export (`Verified`):** Gambar dekode di RAM (`io.BytesIO`), tidak pernah disimpan ke disk server, dan log sesi dapat diunduh melalui `GET /api/logs/csv`.

## 11. System Architecture

```mermaid
flowchart LR
    subgraph Client["Frontend (React + TypeScript + Tailwind)"]
        UI[UploadPanel & Threshold Sliders]
        PV[PreviewCanvas + Headcount KPI]
        TB[AttendanceTable + CSV Download]
    end

    subgraph Server["Backend (FastAPI Modular Service)"]
        API["REST API (/api/count, /api/logs/csv, /api/health)"]
        PRE["Letterbox 640x640 RGB + [0,1] NCHW Float32"]
        ORT["ONNX Runtime CPU (models/attendance_noface.onnx)"]
        POST["OpenCV NMS + 30% Top-Region Gaussian Privacy Blur"]
        MEM["In-Memory Biometric-Free Session Log"]
    end

    UI -->|Multipart FormData| API
    API --> PRE --> ORT --> POST
    POST --> MEM
    POST -->|Annotated JPEG Base64 + Count| PV
    MEM --> TB
```

Arsitektur lengkap diuraikan pada [docs/id/architecture.md](docs/id/architecture.md) dan [docs/en/architecture.md](docs/en/architecture.md).

## 12. End-to-End Workflow

1. **Audit & Kurasi Data:** Memindai `crowdhuman_yolo_15k`, memverifikasi bounding box ter-normalisasi `[0, 1]`, menyatukan kelas anotasi menjadi `0: person`, dan membuang duplikat biner MD5.
2. **Stratified Split:** Membagi `2.500` gambar bersih secara berstrata berdasarkan `density_band` menjadi `1.800` train, `350` val, dan `350` test (`seed = 42`).
3. **Benchmark & Seleksi Champion:** Mengevaluasi `baseline_yolov8n_zeroshot`, `yolov8n_finetuned`, dan `yolo11n_finetuned` pada split validasi, lalu mengunci `yolov8n_finetuned` berdasarkan *Validation Count MAE* terendah (`0,780`).
4. **Held-Out Evaluation & Export:** Menguji champion sekali pada split `test` (`Count MAE = 0,791`), mengekspor ke `models/attendance_noface.onnx` (`opset=17`), memverifikasi dengan `onnx.checker` dan `onnxruntime`, serta mencatat checksum SHA-256 di `reports/artifact_manifest.json`.
5. **Serving & Live Inference:** Backend FastAPI memuat `models/attendance_noface.onnx` di CPU dan melayani antarmuka React untuk inferensi interaktif dan ekspor log CSV.

## 13. Dataset Sources dan Provenance

| Sumber Data | Identitas & Lokasi | Jumlah Berkas Ditemukan | Status Penggunaan |
|---|---|---|---|
| **CrowdHuman YOLO 15k (Primary Supervised)** | Sumber asli: [CrowdHuman Benchmark (Shao et al., 2018)](https://www.crowdhuman.org/) · Paket dataset Kaggle: `wafabila/day-61-dataset` (`/kaggle/input/datasets/wafabila/day-61-dataset/day61_attendance_noface/crowdhuman_yolo_15k`) | `30.000` gambar & `15.000` label YOLO `.txt` (`30.000` pasangan stem cocok) | **Digunakan** (`2.500` sampel bersih terdeduplikasi MD5) |
| **DataCluster Crowd HD 3k (Auxiliary Unlabeled)** | Paket dataset Kaggle: `/kaggle/input/datasets/wafabila/day-61-dataset/day61_attendance_noface/datacluster_crowd_hd_3k` | `100` gambar HD kerumunan (`0` file label `.txt` terpadu) | **Tidak digunakan untuk training** (diaudit terpisah di `reports/auxiliary_sources_audit.json`) |

- **Catatan Penyimpanan Lokal:** Sesuai standar arsitektur, folder `datasets/` **tidak disimpan di dalam repository Git**; seluruh metadata audit tersimpan di `reports/dataset_audit.json` dan `reports/split_manifest.csv`.
- **Cara Memperoleh Kembali Dataset Asli:** Unduh melalui halaman resmi [CrowdHuman (`crowdhuman.org`)](https://www.crowdhuman.org/) atau melalui Kaggle Dataset `wafabila/day-61-dataset` menggunakan Kaggle CLI (`kaggle datasets download -d wafabila/day-61-dataset`). Detail lengkap tersedia pada [docs/id/dataset_provenance.md](docs/id/dataset_provenance.md).

## 14. Dataset Licensing dan Attribution

- **CrowdHuman:** Disediakan oleh Megvii Research untuk keperluan penelitian non-komersial dan akademik; pengguna wajib mematuhi ketentuan lisensi asli pada [crowdhuman.org](https://www.crowdhuman.org/).
- **DataCluster Crowd HD:** Diaudit sebagai sumber tambahan *unlabeled* tanpa dimasukkan ke bobot model yang didistribusikan.
- **Kode Proyek ini:** Dilisensikan di bawah **MIT License** (`LICENSE`).

## 15. Dataset Discovery dan Audit

Berdasarkan `reports/dataset_audit.json`:

- **Total Pasangan Terdeteksi:** `30.000` pasangan gambar-label pada `crowdhuman_yolo_15k`.
- **Kumpulan Sampel Terverifikasi:** `2.500` gambar unik bersih (`0` duplikat MD5 biner dibuang, `0` berkas rusak/kosong dibuang).
- **Statistik Kepadatan Objek (`n_boxes` per gambar):** Rata-rata **`6,87`** orang/gambar, median **`6`** orang/gambar, maksimum **`20`** orang/gambar.
- **Distribusi Pita Kepadatan (*Density Bands*):**
  - `medium_6_15` (`6–15` orang): **`1.502`** gambar (`60,08%`)
  - `small_1_5` (`1–5` orang): **`966`** gambar (`38,64%`)
  - `large_16_plus` (`16+` orang): **`32`** gambar (`1,28%`)

![Dataset Overview](assets/plots/01_dataset_overview.png)

*Gambar 1 (`assets/plots/01_dataset_overview.png`): Distribusi jumlah orang per gambar di seluruh split (`train`, `val`, `test`) dan proporsi kategori kepadatan (`medium_6_15`, `small_1_5`, `large_16_plus`).*

## 16. Label / Class Definitions

- **Kelas Tunggal `0: person`:** Seluruh anotasi individu pada CrowdHuman dikonsolidasikan menjadi satu kelas target `0` (`person`) dengan format YOLO ter-normalisasi `(class_id, x_center, y_center, width, height)` dalam rentang `[0.0, 1.0]`. Konsolidasi ini memastikan setiap peserta dihitung tepat satu kali tanpa membedakan atribut wajah atau bagian tubuh terpisah.

## 17. Data Cleaning dan Preprocessing

1. **Validasi Dimensi & Integritas:** Menolak gambar dengan lebar atau tinggi `< 64 px` serta memeriksa keterbacaan berkas via `PIL.Image`.
2. **Validasi Koordinat YOLO:** Memastikan setiap baris label memiliki minimal 5 kolom dengan `0.0 <= xc, yc <= 1.0` dan `0.0 < bw, bh <= 1.0`.
3. **Preprocessing Inferensi (`640x640` Letterbox):** Mengubah ukuran gambar mempertahankan rasio aspek dengan bantalan abu-abu RGB `(114, 114, 114)`, mengubah tata letak HWC ke NCHW, dan menormalisasi piksel `uint8` ke `float32` dalam `[0.0, 1.0]`.

## 18. Dataset Split dan Sample Distribution

Pembagian dataset dilakukan secara berstrata (*stratified split*, `seed = 42`) berdasarkan `density_band` (sumber: `reports/split_summary.csv`):

| Split | `small_1_5` | `medium_6_15` | `large_16_plus` | Total Gambar | Proporsi |
|---|---:|---:|---:|---:|---:|
| **Train** | 696 | 1.082 | 22 | **1.800** | 72,0% |
| **Validation** | 135 | 210 | 5 | **350** | 14,0% |
| **Test (Held-Out)** | 135 | 210 | 5 | **350** | 14,0% |
| **Total** | **966** | **1.502** | **32** | **2.500** | **100,0%** |

## 19. Duplicate / Leakage Assessment

Berdasarkan `reports/leakage_audit.json`:

- **Deduplikasi MD5 Biner:** Setiap berkas gambar di-hash menggunakan MD5 sebelum pembagian split (`exact_md5_duplicates_removed: 0` pada pool 2.500 sampel).
- **Isolasi Split:** Himpunan indeks dan MD5 antara `train`, `val`, dan `test` terverifikasi saling lepas (*disjoint*). Pemilihan model champion dikunci sepenuhnya menggunakan metrik `val` sebelum menyentuh split `test`.
- **Keterbatasan Audit Kebocoran:** Deduplikasi dilakukan berbasis MD5 biner eksak; gambar serupa secara visual dari sudut kamera berdekatan (*near-duplicate burst frames*) belum dikelompokkan dengan *perceptual hash* (`pHash`).

## 20. Model Architecture

- **Champion Model (`yolov8n_finetuned`):** Arsitektur detektor satu tahap **YOLOv8n** (*CSPDarknet backbone + PAN-FPN neck + decoupled anchor-free Detect head*), dikonfigurasi ulang untuk `nc = 1` (`0: person`).
- **Kompleksitas Terukur (Fused):** `73` layer, **`3.132.707`** parameter, **`8,6 GFLOPs`** pada resolusi `640x640`.
- **Kandidat Pembanding:**
  1. `baseline_yolov8n_zeroshot`: Bobot *pretrained* COCO `yolov8n.pt` (80 kelas, difilter ke indeks kelas `0: person`).
  2. `yolo11n_finetuned`: YOLO11n (`101` layer fused, `2.597.051` parameter, `6,4 GFLOPs`) yang dilatih dengan hiperparameter identik.

## 21. Experiment Design dan Baseline

- **Baseline:** `baseline_yolov8n_zeroshot` mengukur kemampuan detektor umum COCO tanpa adaptasi domain kerumunan.
- **Metrik Utama (*Primary Metric*):** **Image-Level Count MAE** ($rac{1}{N}\sum_{i=1}^{N}|\hat{c}_i - c_i|$) karena tujuan bisnis aplikasi adalah akurasi jumlah hadirin per ruangan.
- **Metrik Pendukung:** Count RMSE, Count $R^2$, *Within-±2 Persons Accuracy* ($|\hat{c}_i - c_i| \le 2$), serta metrik deteksi objek standar `mAP50`, `mAP50-95`, Precision, dan Recall.

## 22. Training Configuration

Berdasarkan `reports/experiment_config.json` dan log pelatihan Kaggle (`Tesla T4 15 GB`):

- **Seed:** `42` (`PYTHONHASHSEED=42`, PyTorch & NumPy deterministic seed)
- **Resolusi & Batch:** `imgsz = 640`, `batch_size = 16`, `epochs = 12`, `patience = 5`
- **Optimizer:** `AdamW` (`lr0 = 0.002`, `momentum = 0.9`, `weight_decay = 0.0005`, AMP aktif)
- **Threshold Inferensi:** `conf_thresh = 0.30`, `iou_thresh = 0.50`

## 23. Champion Model Selection Logic

Aturan seleksi: memilih kandidat terlatih (*fine-tuned*) dengan **Validation Count MAE terendah**.

## 24. Validation Metrics

Hasil perbandingan seluruh kandidat pada split **Validation (`n = 350` gambar, `2.431` instans orang)** dari `reports/validation_comparison.csv`:

| Model | Fine-Tuned | Val Count MAE | Val Count RMSE | Val $R^2$ | Val Within ±2 | Val mAP50 | Val mAP50-95 | Val Precision | Val Recall |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `baseline_yolov8n_zeroshot` | Tidak | 3,183 | 4,740 | -0,722 | 56,3% | — | — | — | — |
| `yolo11n_finetuned` | Ya | 0,911 | 1,863 | 0,734 | 86,9% | 0,9572 | 0,8715 | 0,9295 | 0,8926 |
| **`yolov8n_finetuned` (Champion)** | **Ya** | **0,780** | **1,541** | **0,818** | **91,7%** | **0,9618** | **0,8846** | **0,9344** | **0,9050** |

![Validation Comparison](assets/plots/02_validation_comparison.png)

*Gambar 2 (`assets/plots/02_validation_comparison.png`): Perbandingan Count MAE (lebih rendah lebih baik) dan Within-±2 Persons Accuracy (lebih tinggi lebih baik) pada split validasi.*

## 25. Final Held-Out Test Metrics

Evaluasi final dilakukan **satu kali** menggunakan `yolov8n_finetuned` pada split **Held-Out Test (`n = 350` gambar, `2.421` instans orang)** dari `reports/test_metrics.json`:

| Metrik Evaluasi | Nilai Held-Out Test | Interval Kepercayaan / Catatan |
|---|---:|---|
| **Count MAE (Primary)** | **`0,791` orang** | **95% Bootstrap CI (500 resamples): `0,677 – 0,924`** |
| **Count RMSE** | **`1,528` orang** | Akar rata-rata galat kuadrat tingkat gambar |
| **Count $R^2$** | **`0,823`** | Koefisien determinasi antara prediksi & ground truth |
| **Within-±2 Persons Accuracy** | **`90,6%`** | `317 / 350` gambar memiliki selisih $\le 2$ orang |
| **Object Detection `mAP50`** | **`0,9562`** | Evaluasi IoU=0.50 pada 2.421 kotak anotasi |
| **Object Detection `mAP50-95`** | **`0,8740`** | Evaluasi COCO-style IoU 0.50:0.95 |
| **Box Precision / Recall** | **`0,945` / `0,876`** | Presisi tinggi meminimalkan *false positive* |

![Held-Out Test Evaluation](assets/plots/03_test_evaluation.png)

*Gambar 3 (`assets/plots/03_test_evaluation.png`): Kiri — Scatter plot jumlah prediksi vs ground truth pada test set (`MAE = 0,791`, `R² = 0,823`). Kanan — Histogram galat bertanda (`Pred - True`).*

## 26. Per-Class Metrics dan Confusion Matrix

Karena tugas dirumuskan sebagai deteksi objek satu kelas (`0: person`) untuk penghitungan okupansi anonim, evaluasi per-segmen dilakukan berdasarkan **pita kepadatan kerumunan (*density band*)** pada `reports/test_by_density_band.csv` (matriks konfusi multi-kelas tidak berlaku untuk detektor 1-kelas):

| Density Band | Jumlah Gambar (`n`) | Rata-Rata Orang Asli | Test Count MAE | Signed Bias (`Pred - True`) | Within-±2 Accuracy |
|---|---:|---:|---:|---:|---:|
| `small_1_5` (`1–5` orang) | 135 | 3,444 | **0,630** | -0,200 | **94,8%** |
| `medium_6_15` (`6–15` orang) | 210 | 8,905 | **0,881** | -0,567 | **88,1%** |
| `large_16_plus` (`16+` orang) | 5 | 17,200 | **1,400** | -1,400 | **80,0%** |

## 27. Error Analysis dan Results Interpretation

- **Dampak Fine-Tuning:** Adaptasi pada domain CrowdHuman menurunkan *Validation Count MAE* sebesar **75,5%** (`3,183` menjadi `0,780`) dan menaikkan *Within-±2 Accuracy* dari `56,3%` menjadi `91,7%`.
- **Pola Galat (*Undercounting Bias*):** Nilai *signed bias* negatif pada seluruh pita kepadatan (`-0,200` pada ruangan kecil, `-0,567` pada sedang, dan `-1,400` pada padat) menunjukkan model cenderung sedikit *undercount* (melewatkan orang yang tertutup penuh oleh orang di depannya) daripada menghasilkan deteksi palsu (*false positive*), sejalan dengan nilai *Box Precision* (`0,945`) yang lebih tinggi dibanding *Recall* (`0,876`).

![Test Privacy Counting Grid](assets/examples/test_privacy_counting_grid.png)

*Gambar 4 (`assets/examples/test_privacy_counting_grid.png`): Contoh prediksi nyata model champion pada 6 sampel held-out test dengan kotak deteksi anonim dan 30% Gaussian blur pada area kepala.*

## 28. Model Artifacts dan Inference Contracts

Seluruh artefak model tersimpan di `models/` dan terverifikasi SHA-256 pada `reports/artifact_manifest.json`:

| Berkas | Ukuran | SHA-256 Checksum | Deskripsi |
|---|---:|---|---|
| `models/attendance_noface.onnx` | `12.746.235 bytes` (`12,16 MB`) | `4d52b6333da973fe4c0d7d8f756a813c37371fb8652cb386b7cd333714b5b3c4` | Model ONNX opset 17 siap inferensi CPU |
| `models/yolov8n_finetuned.pt` | `6.493.890 bytes` (`6,19 MB`) | `2d81f6e335c35be4714c334c20b706e1bb1f6d752459403bc3f0d9337aa0581d` | Checkpoint PyTorch Ultralytics champion |
| `models/model_metadata.json` | `583 bytes` | `eb39c19539cb5a03c173253924a5e4a4c1b7bb951c98ff74f0fb1736b148f8f5` | Spesifikasi tensor, threshold, dan mode privasi |

- **Kontrak Tensor ONNX (`reports/onnx_validation.json`):**
  - **Input:** `images` · tipe `float32` · bentuk `[1, 3, 640, 640]` (RGB letterbox ter-normalisasi `[0, 1]`).
  - **Output:** `output0` · tipe `float32` · bentuk `[1, 5, 8400]` (`xc, yc, w, h, conf` untuk 8.400 kandidat anchor sebelum NMS).
  - **Latensi Terverifikasi:** Median `101,6 ms` pada Intel Xeon CPU (Kaggle) dan `33,4–62,38 ms` pada pengujian aplikasi lokal.

## 29. Backend dan API Capabilities

Backend berada di `backend/app/` dengan arsitektur berlapis (`core`, `schemas`, `inference`, `services`, `api/routes`):

| Method | Endpoint | Fungsi |
|---|---|---|
| `GET` | `/api/health` | Memeriksa kesiapan sesi ONNX Runtime dan status mode tanpa biometrik |
| `GET` | `/api/metrics` | Mengembalikan metadata model serta laporan evaluasi validasi & test |
| `POST` | `/api/count` | Menerima unggahan gambar (`file`), `room_name`, `conf_thresh`, `iou_thresh`, dan `privacy_blur`; menjalankan inferensi ONNX CPU dan mengembalikan jumlah hadirin, daftar kotak, pratinjau JPEG ter-blur Base64, serta log sesi terbaru |
| `GET` | `/api/logs` | Mengambil riwayat log kehadiran anonim pada sesi aktif (maks 100 entri) |
| `DELETE` | `/api/logs` | Menghapus seluruh log sesi dalam memori |
| `GET` | `/api/logs/csv` | Mengekspor log sesi ke berkas CSV (`attendance_noface_log.csv`) |

## 30. Frontend dan User Workflow

Frontend berada di `frontend/src/` (React 18 + TypeScript + Vite + Tailwind CSS):

1. Pengguna memeriksa indikator status **`ONNX Runtime Ready`** dan kartu metrik evaluasi di bagian atas.
2. Pengguna mengisi nama ruangan (`Room / Session Name`), memilih berkas foto (`JPG/PNG/WEBP`), menyesuaikan slider `Confidence Threshold` (`0,30`) dan `NMS IoU Threshold` (`0,50`), serta memastikan **`Apply 30% Head Privacy Blur`** aktif.
3. Setelah mengklik **`Count Anonymous Headcount`**, frontend memanggil `POST /api/count`, menampilkan gambar hasil deteksi dengan kepala ter-blur, memperbarui jumlah hadirin dan latensi, serta menambahkan baris baru pada tabel **Anonymous Attendance Log** dengan tombol **`Export CSV`**.

![Live Application Screenshot](assets/screenshots/Screenshot%202026-12-16%20215416.png)

*Gambar 5 (`assets/screenshots/Screenshot 2026-12-16 215416.png`): Tangkapan layar nyata aplikasi Attendance NoFace yang berjalan secara lokal (`localhost:5173` terhubung ke FastAPI ONNX backend), menampilkan deteksi **16 Attendees** (`large_16_plus`, `33,96 ms`) dengan 30% head privacy blur aktif pada foto dewan kuliah.*

## 31. Repository Structure Aktual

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
│   ├── artifact_manifest.json
│   ├── auxiliary_sources_audit.json
│   ├── dataset_audit.json
│   ├── experiment_config.json
│   ├── leakage_audit.json
│   ├── onnx_validation.json
│   ├── split_manifest.csv
│   ├── split_summary.csv
│   ├── test_by_density_band.csv
│   ├── test_metrics.json
│   ├── test_per_image_counts.csv
│   ├── validation_comparison.csv
│   └── validation_selection.json
├── assets/
│   ├── README.md
│   ├── plots/
│   │   ├── 01_dataset_overview.png
│   │   ├── 02_validation_comparison.png
│   │   └── 03_test_evaluation.png
│   ├── examples/
│   │   └── test_privacy_counting_grid.png
│   ├── screenshots/
│   │   └── Screenshot 2026-12-16 215416.png
│   └── diagrams/
│       └── inference_pipeline.mmd
├── backend/
│   ├── README.md
│   ├── AGENTS.md
│   ├── requirements.txt
│   ├── app/
│   │   ├── main.py
│   │   ├── api/routes/attendance.py
│   │   ├── core/config.py
│   │   ├── inference/onnx_detector.py
│   │   ├── schemas/attendance.py
│   │   └── services/attendance_service.py
│   └── tests/
│       └── test_api.py
├── frontend/
│   ├── README.md
│   ├── AGENTS.md
│   ├── package.json
│   ├── package-lock.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── index.html
│   └── src/
│       ├── main.tsx
│       ├── App.tsx
│       ├── components/
│       ├── pages/
│       ├── hooks/
│       ├── services/
│       ├── types/
│       └── styles/
├── docs/
│   ├── README.md
│   ├── id/
│   └── en/
└── scripts/
    ├── README.md
    └── verify_repo.py
```

## 32. Hardware / Software Requirements

- **Inferensi Lokal (Aplikasi Web):** CPU x86_64/ARM64 modern, RAM minimal 2 GB, Python `3.10+` (`3.11.9` terverifikasi), Node.js `18+` (untuk build/dev frontend). Tidak memerlukan GPU.
- **Pelatihan Ulang Notebook:** GPU NVIDIA dengan VRAM minimal 8 GB (terverifikasi pada Kaggle `Tesla T4 15 GB`), PyTorch `2.11+`, Ultralytics `8.4+`.

## 33. Installation dan Environment Setup

```powershell
# 1. Clone repository
git clone https://github.com/MENSTRUE/attendance-noface.git
Set-Location attendance-noface

# 2. Instal dependensi backend Python
pip install -r backendequirements.txt

# 3. (Opsional) Instal dependensi frontend Node.js
Set-Location frontend
npm install
Set-Location ..
```

## 34. How to Run dan Example Commands

```powershell
# Mode 1: Jalankan Backend FastAPI + ONNX CPU (dari root repository)
$env:PYTHONPATH = "$PWDackend"
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

# Mode 2: Jalankan Frontend Vite Dev Server pada terminal kedua (http://localhost:5173)
Set-Location frontend
npm run dev
```

Contoh pengujian cepat melalui `curl` / PowerShell terhadap gambar contoh lokal:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/api/count" `
  -F "file=@assets/examples/test_privacy_counting_grid.png" `
  -F "room_name=Lecture Hall B-204" `
  -F "conf_thresh=0.30" `
  -F "privacy_blur=true"
```

## 35. End-to-End Testing

```powershell
# 1. Jalankan suite pengujian API & ONNX Runtime (4 test case)
pytest backend	ests -v

# 2. Jalankan audit struktur & verifikasi tensor ONNX (memerlukan paket `onnx`)
python scriptserify_repo.py
```

Hasil pengujian terverifikasi pada lingkungan lokal (`Python 3.11.9`): `4 passed in 0.88s` (`test_health_endpoint`, `test_metrics_endpoint`, `test_count_validation_rejects_bad_threshold`, `test_count_and_csv_export`).

## 36. Reproducibility dan Experiment Lineage

- Seluruh eksperimen diatur oleh `seed = 42` di `notebooks/day61_attendance_noface.ipynb` dan tercatat di `reports/experiment_config.json`.
- Integritas seluruh berkas artefak dapat diaudit ulang dengan mencocokkan nilai SHA-256 terhadap `reports/artifact_manifest.json`.
- Panduan pemulihan dan reproduksi lengkap tersedia pada [docs/id/reproducibility.md](docs/id/reproducibility.md) dan [docs/en/reproducibility.md](docs/en/reproducibility.md).

## 37. Deployment Readiness dan Guidance

- **Status:** Prototipe riset fungsional siap deploy internal (*single-node classroom/campus server*).
- **Single-Process Deployment:** Jalankan `cd frontend && npm run build` untuk menghasilkan `frontend/dist/`. Saat `frontend/dist/` tersedia, `backend/app/main.py` otomatis melayani antarmuka web statis pada `/` sekaligus API pada `/api/*` dalam satu proses Uvicorn/Gunicorn.
- Panduan deployment dan checklist keamanan lengkap tersedia pada [docs/id/deployment.md](docs/id/deployment.md) dan [docs/en/deployment.md](docs/en/deployment.md).

## 38. Security, Privacy, dan Data Handling

- **Zero Facial Biometrics:** Tidak ada model ekstraksi fitur wajah, pengenalan identitas, atau basis data wajah.
- **Pemrosesan Ephemeral di RAM:** Berkas gambar yang diunggah dibaca ke buffer memori (`io.BytesIO`), diinferensi secara lokal oleh ONNX Runtime, dan langsung dibuang setelah respons dikirim—tidak ada gambar mentah yang ditulis ke disk server.
- **30% Head Privacy Blur:** Area 30% teratas setiap kotak deteksi diburamkan menggunakan `cv2.GaussianBlur` sebelum dikembalikan ke klien.

## 39. Known Limitations

1. **Sampel Padat Terbatas:** Split `test` hanya memiliki `5` gambar pada kategori `large_16_plus`, sehingga estimasi galat pada aula berkapasitas besar memiliki varians lebih tinggi (`MAE = 1,400`, bias `-1,400`).
2. **Heuristik Blur 30%:** Pemburaman 30% bagian atas kotak mengasumsikan postur berdiri atau duduk tegak; pada pose membungkuk atau rebahan, posisi kepala dapat bergeser.
3. **Kotak Penuh pada Baris Depan:** Pada sudut kamera jarak dekat, kotak deteksi `person` mencakup bagian tubuh atas hingga sandaran kursi di belakangnya.
4. **Tanpa Pelacakan Lintas-Frame:** Setiap permintaan `/api/count` bersifat independen dan belum menggabungkan pelacakan objek (*object tracking*) antar-frame video.

## 40. Claim Boundaries

- **Terverifikasi:** Pelatihan pada `1.800` gambar CrowdHuman, evaluasi held-out pada `350` gambar (`Count MAE = 0,791`, `mAP50 = 0,9562`), validasi graf ONNX (`passed = true`), pengujian `pytest` API (`4/4`), dan demo UI langsung pada foto ruang kuliah (`16 Attendees`, `33,96 ms`).
- **Tidak Diklaim:** Kepatuhan audit hukum formal tanpa tinjauan kebijakan institusi setempat, kemampuan identifikasi personal, maupun kesiapan *high-availability* multi-kamera RTSP.

## 41. Roadmap dan Improvement Priorities

- **P1 (Prioritas Tinggi):** Menambahkan fitur gambar poligon area (*ROI Polygon Masking*) agar objek di luar area kursi mahasiswa dapat diabaikan.
- **P2 (Prioritas Menengah):** Menambahkan dukungan unggah *batch* multi-gambar dalam satu sesi kelas serta kalibrasi ambang kepercayaan adaptif untuk ruangan padat `16+` orang.
- **P3 (Prioritas Lanjutan):** Integrasi *frame-sampling* terjadwal dari kamera ruangan dengan penghapusan memori otomatis (*zero-retention*).

## 42. Troubleshooting

- **`ModuleNotFoundError: No module named 'app'` saat menjalankan Uvicorn:** Pastikan perintah dijalankan dari root repo dengan `$env:PYTHONPATH = "$PWDackend"` sebelum `uvicorn app.main:app ...`.
- **`ModuleNotFoundError: No module named 'onnx'` saat menjalankan `scripts/verify_repo.py`:** Instal `pip install onnx` (backend utama hanya memerlukan `onnxruntime`, sedangkan skrip audit memerlukan `onnx`).
- **Gagal mengunduh gambar uji dari Wikimedia (`HTTP 429`):** Server Wikimedia membatasi permintaan otomatis tanpa header kontak; gunakan gambar lokal dari `assets/examples/` atau simpan gambar uji secara manual melalui browser.

## 43. FAQ

- **Apakah aplikasi ini menyimpan foto ruang kelas yang diunggah?** Tidak. Gambar hanya diproses sementara di RAM dan tidak disimpan ke penyimpanan lokal maupun cloud.
- **Apakah perlu GPU untuk menjalankan aplikasi ini?** Tidak. Model `models/attendance_noface.onnx` berjalan penuh di CPU melalui `CPUExecutionProvider`.
- **Di mana dataset mentah disimpan?** Dataset tidak disertakan di GitHub; rujuk [docs/id/dataset_provenance.md](docs/id/dataset_provenance.md) untuk tautan dan cara mengunduh ulang.

## 44. License dan Third-Party Attribution

- Kode sumber dan dokumentasi proyek ini dilisensikan di bawah **MIT License** ([LICENSE](LICENSE)).
- Arsitektur deteksi menggunakan **Ultralytics YOLOv8** dan data pelatihan bersumber dari **CrowdHuman** (Shao et al., 2018).

## 45. References dan Additional Documentation

- **Referensi Ilmiah:**
  1. Shao, S., Zhao, Z., Li, B., Xiao, T., Yu, G., Zhang, X., & Sun, J. (2018). *CrowdHuman: A Benchmark for Detecting Human in a Crowd*. arXiv:1805.00123.
  2. Jocher, G., Chaurasia, A., & Qiu, J. (2023). *Ultralytics YOLOv8*.
- **Indeks Dokumentasi Detail Bilingual:**
  - **Bahasa Indonesia (`docs/id/`):** [README](docs/id/README.md) · [Dataset Provenance](docs/id/dataset_provenance.md) · [Methodology](docs/id/methodology.md) · [Experiments](docs/id/experiments.md) · [Model Card](docs/id/model_card.md) · [Evaluation](docs/id/evaluation.md) · [Architecture](docs/id/architecture.md) · [Reproducibility](docs/id/reproducibility.md) · [Deployment](docs/id/deployment.md) · [Limitations](docs/id/limitations.md) · [Troubleshooting](docs/id/troubleshooting.md)
  - **English (`docs/en/`):** [README](docs/en/README.md) · [Dataset Provenance](docs/en/dataset_provenance.md) · [Methodology](docs/en/methodology.md) · [Experiments](docs/en/experiments.md) · [Model Card](docs/en/model_card.md) · [Evaluation](docs/en/evaluation.md) · [Architecture](docs/en/architecture.md) · [Reproducibility](docs/en/reproducibility.md) · [Deployment](docs/en/deployment.md) · [Limitations](docs/en/limitations.md) · [Troubleshooting](docs/en/troubleshooting.md)

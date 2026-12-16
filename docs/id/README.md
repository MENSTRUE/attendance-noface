# Dokumentasi Teknis Bahasa Indonesia — Day 61: Attendance NoFace

Selamat datang di dokumentasi teknis lengkap **Attendance NoFace** (`https://github.com/MENSTRUE/attendance-noface.git`). Seluruh angka, metrik, dan spesifikasi pada dokumen ini merujuk langsung pada berkas audit di `reports/` dan model terverifikasi di `models/`.

## Daftar Dokumen
1. [Asal-Usul & Audit Dataset (`dataset_provenance.md`)](dataset_provenance.md) — Tautan sumber asli CrowdHuman & Kaggle, versi, lisensi, statistik audit 2.500 gambar, serta cara mengunduh ulang.
2. [Metodologi & Preprocessing (`methodology.md`)](methodology.md) — Konsolidasi kelas `0: person`, preprocessing letterbox `640x640`, arsitektur YOLOv8n/YOLO11n, dan post-processing *30% head blur*.
3. [Desain & Perbandingan Eksperimen (`experiments.md`)](experiments.md) — Konfigurasi training Kaggle `Tesla T4`, perbandingan baseline zero-shot vs fine-tuning, dan logika pemilihan champion.
4. [Model Card (`model_card.md`)](model_card.md) — Tujuan penggunaan, spesifikasi input/output ONNX, checksum SHA-256, metrik evaluasi, dan batasan etis/privasi.
5. [Evaluasi Held-Out & Analisis Galat (`evaluation.md`)](evaluation.md) — Hasil uji final pada 350 gambar test (`MAE = 0,791`, `mAP50 = 0,9562`), interval kepercayaan 95%, dan breakdown per kepadatan.
6. [Arsitektur Sistem & Kontrak API (`architecture.md`)](architecture.md) — Diagram alur data FastAPI + ONNX Runtime + React serta spesifikasi endpoint REST.
7. [Reproduksibilitas, Backup & Pemulihan Bencana (`reproducibility.md`)](reproducibility.md) — Panduan reproduksi dari nol, verifikasi checksum SHA-256, strategi backup, dan *disaster recovery*.
8. [Panduan Deployment (`deployment.md`)](deployment.md) — Konfigurasi environment variables, mode penyajian single-process, dan checklist kesiapan deployment.
9. [Keterbatasan & Batas Klaim (`limitations.md`)](limitations.md) — Analisis keterbatasan teknis, bias *undercounting*, dan pemisahan klaim terverifikasi vs belum diuji.
10. [Pemecahan Masalah (`troubleshooting.md`)](troubleshooting.md) — Solusi untuk masalah umum saat menjalankan backend, frontend, pengujian, maupun pengunduhan dataset.

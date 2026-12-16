# Model Card — Attendance NoFace (`yolov8n_finetuned` ONNX)
- **Tugas:** Deteksi objek 1-kelas (`0: person`) untuk penghitungan kehadiran anonim (*privacy-preserving headcount*).
- **Data Latih:** `2,500` gambar unik beranotasi dari `crowdhuman_yolo_15k` (`1,800` train / `350` val / `350` test, terdeduplikasi MD5).
- **Performa Held-Out Test (`n=350`):** Count MAE `0.791` (`95% CI: 0.677–0.924`), `mAP50 = 0.9562`, `mAP50-95 = 0.874`, `Within ±2 = 90.6%`.
- **Keterbatasan:** Tidak melakukan pelacakan identitas lintas-frame dan mengalami penurunan akurasi pada kerumunan sangat padat (`16+` orang, MAE `1.400`).

# Arsitektur Sistem — Attendance NoFace (Day 61)
1. **Input Frame:** Pengguna mengunggah foto ruangan/kelas melalui React UI atau endpoint `POST /api/count`.
2. **Preprocessing:** Gambar diubah ukurannya ke `640x640` dengan *letterbox padding* (`114, 114, 114`) dan dinormalisasi ke `[0.0, 1.0]` NCHW `float32`.
3. **ONNX Inference:** `models/attendance_noface.onnx` (`yolov8n_finetuned`) dijalankan secara lokal di CPU menggunakan `onnxruntime`.
4. **NMS & Privacy Blur:** Non-Maximum Suppression (`IoU=0.50`, `conf=0.30`) menyaring kotak deteksi orang, lalu 30% bagian atas setiap kotak (area kepala/wajah) diberi *Gaussian blur*.
5. **Anonymous Logging:** Hanya jumlah hadirin (`headcount`), pita kepadatan, dan latensi yang dicatat ke log sesi CSV—tanpa menyimpan gambar mentah maupun identitas wajah.

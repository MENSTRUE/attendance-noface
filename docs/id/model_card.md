# Model Card — Attendance NoFace (`yolov8n_finetuned` ONNX)

## 1. Detail Model
- **Nama & Versi:** `attendance_noface.onnx` v1.0.0 (`yolov8n_finetuned`)
- **Arsitektur:** Ultralytics YOLOv8n (`73` layer fused, `3.132.707` parameter, `8,6 GFLOPs`)
- **Format Distribusi:** ONNX Opset 17 (`12,16 MB`) + PyTorch `.pt` (`6,19 MB`)
- **SHA-256 (`attendance_noface.onnx`):** `4d52b6333da973fe4c0d7d8f756a813c37371fb8652cb386b7cd333714b5b3c4`

## 2. Intended Use & Out-of-Scope
- **Penggunaan Utama:** Penghitungan jumlah hadirin anonim (*headcount*) di ruang kelas, ruang kuliah, laboratorium, atau aula acara dari satu *frame* gambar.
- **Penggunaan Terlarang / Di Luar Cakupan:** Pengenalan wajah, verifikasi identitas individu, pengawasan biometrik berkelanjutan, atau pengambilan keputusan disipliner/akademik otomatis tanpa verifikasi manusia.

## 3. Data Pelatihan & Evaluasi
- Dilatih pada `1.800` gambar CrowdHuman (`crowdhuman_yolo_15k`), dipilih pada `350` gambar validasi, dan dievaluasi pada `350` gambar held-out test (`2.421` instans orang).

## 4. Ringkasan Performa Held-Out Test
- **Count MAE:** `0,791` (`95% CI: 0,677–0,924`) · **Count RMSE:** `1,528` · **Count $R^2$:** `0,823`
- **Within-±2 Accuracy:** `90,6%` (`94,8%` pada `1–5` orang; `88,1%` pada `6–15` orang; `80,0%` pada `16+` orang)
- **mAP50:** `0,9562` · **mAP50-95:** `0,8740`

## 5. Pertimbangan Privasi & Keamanan
- Model hanya mendeteksi keberadaan tubuh/orang (`0: person`) dan tidak mengekstrak vektor biometrik wajah.
- Pada lapisan aplikasi, 30% bagian atas kotak deteksi otomatis diburamkan (*Gaussian blur*) dan gambar mentah diproses hanya di RAM.

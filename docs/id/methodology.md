# Metodologi & Alur Pemrosesan

## 1. Perumusan Tugas (*Single-Class Anonymous Detection*)
Anotasi asli CrowdHuman mencakup beberapa variasi kotak tubuh/kepala. Untuk kebutuhan penghitungan kehadiran ruang kelas tanpa biometrik wajah, seluruh anotasi valid dikonsolidasikan menjadi satu kelas tunggal **`0: person`** dengan koordinat ter-normalisasi `(xc, yc, w, h) in [0, 1]`.

## 2. Pembagian Data Berstrata (*Stratified Splitting*)
Untuk mencegah ketimpangan distribusi kepadatan kerumunan antar-split, seluruh `2.500` gambar dibagi menggunakan `train_test_split` berstrata berdasarkan `density_band` (`seed = 42`):
- **Train:** `1.800` gambar (`72%`)
- **Validation:** `350` gambar (`14%`)
- **Held-Out Test:** `350` gambar (`14%`)

## 3. Preprocessing & Augmentasi
- **Pelatihan:** Augmentasi standar Ultralytics (`mosaic=1.0` ditutup pada 10 epoch terakhir, `fliplr=0.5`, `hsv_h=0.015`, `hsv_s=0.7`, `hsv_v=0.4`, serta Albumentations ringan `Blur`, `MedianBlur`, `ToGray`, `CLAHE` masing-masing `p=0.01`).
- **Inferensi Deterministik:** Gambar diubah ukurannya ke `640x640` menggunakan *letterbox resize* (bantalan RGB `114, 114, 114`), dikonversi ke format NCHW `float32`, dan diskalakan ke `[0.0, 1.0]`.

## 4. Arsitektur Model & Post-Processing Privasi
1. **Deteksi:** `YOLOv8n` (`3.132.707` parameter fused, `8,6 GFLOPs`) memprediksi `8.400` kandidat kotak per gambar.
2. **Penyaringan:** Ambang kepercayaan `conf_thresh = 0.30` diikuti OpenCV Non-Maximum Suppression (`iou_thresh = 0.50`).
3. **Privacy Blur 30%:** Pada setiap kotak deteksi `(x1, y1, x2, y2)`, wilayah atas dari `y1` hingga `y1 + max(8, int((y2 - y1) * 0.30))` diburamkan dengan `cv2.GaussianBlur(..., (21, 21), 0)` sebelum gambar dirender ke klien.

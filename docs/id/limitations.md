# Keterbatasan & Batas Klaim (*Limitations & Claim Boundaries*)

## 1. Keterbatasan Teknis & Penelitian
1. **Ukuran Sampel Kerumunan Sangat Padat (`large_16_plus`):** Hanya terdapat `5` gambar uji pada kategori `16+` orang di split `test`, sehingga interval kepercayaan untuk aula sangat padat lebih lebar dibanding kategori `small_1_5` (`n=135`) dan `medium_6_15` (`n=210`).
2. **Bias Undercounting:** Pada kerumunan bertumpuk, orang di barisan belakang yang hanya terlihat sebagian kecil sering tidak terdeteksi pada `conf_thresh = 0.30` (`signed bias = -1,400` pada `large_16_plus`).
3. **Aproksimasi Blur Kepala 30%:** Pemburaman bagian atas kotak deteksi menggunakan rasio tetap `30%` dari tinggi kotak; pada posisi membungkuk atau kamera sudut ekstrem, area wajah mungkin tidak tertutup sempurna.
4. **Domain Shift:** Model dilatih pada foto statis CrowdHuman; pencahayaan kelas yang sangat redup atau lensa *fisheye* plafon dapat menurunkan *recall*.

## 2. Batas Klaim (*Claim Boundaries*)
- **Terbukti & Terverifikasi:** Deteksi orang satu kelas pada gambar tunggal, penghitungan jumlah hadirin dengan `Test Count MAE = 0,791`, ekspor ONNX CPU valid, API FastAPI teruji `pytest`, dan antarmuka React yang berfungsi pada foto ruang kuliah nyata.
- **Bukan Klaim Proyek:** Sistem ini bukan alat pengenalan identitas individu, bukan sistem absensi berbasis nama mahasiswa, dan belum dilengkapi pelacakan lintas-*frame* video CCTV secara langsung.

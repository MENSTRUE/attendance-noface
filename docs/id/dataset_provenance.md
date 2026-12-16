# Asal-Usul & Audit Dataset (`Dataset Provenance`)

## 1. Identitas & Tautan Sumber Data Asli
Proyek ini tidak menyertakan folder `datasets/` di dalam repository Git demi efisiensi ukuran dan kepatuhan lisensi. Seluruh pelatihan dan evaluasi menggunakan dua sumber data yang diaudit dalam `reports/dataset_audit.json` dan `reports/auxiliary_sources_audit.json`:

1. **Sumber Utama Tersupervisi — CrowdHuman (`crowdhuman_yolo_15k`):**
   - **Publikasi & Situs Resmi:** Shao et al. (2018), *CrowdHuman: A Benchmark for Detecting Human in a Crowd* — [https://www.crowdhuman.org/](https://www.crowdhuman.org/) (arXiv: [https://arxiv.org/abs/1805.00123](https://arxiv.org/abs/1805.00123)).
   - **Paket Dataset Kaggle yang Digunakan:** `wafabila/day-61-dataset` (`https://www.kaggle.com/datasets/wafabila/day-61-dataset`), path internal `/kaggle/input/datasets/wafabila/day-61-dataset/day61_attendance_noface/crowdhuman_yolo_15k`.
   - **Volume Ditemukan:** `30.000` berkas gambar (`.jpg/.png`) dan `15.000` berkas anotasi YOLO `.txt` (`30.000` pasangan stem cocok).
2. **Sumber Tambahan Diaudit Terpisah — DataCluster Crowd HD (`datacluster_crowd_hd_3k`):**
   - **Lokasi Paket Kaggle:** `/kaggle/input/datasets/wafabila/day-61-dataset/day61_attendance_noface/datacluster_crowd_hd_3k`.
   - **Volume Ditemukan:** `100` gambar kerumunan resolusi tinggi tanpa berkas label YOLO `.txt` terpadu (`label_txt_count: 0`).
   - **Status Penggunaan:** **Dikecualikan dari pelatihan tersupervisi** (`used_for_supervised_training: false`) agar tidak mencampur data tak beranotasi ke dalam bobot model.

## 2. Lisensi & Atribusi Data
- **CrowdHuman:** Dilisensikan oleh Megvii Research untuk **penelitian akademik dan penggunaan non-komersial**. Pengguna yang ingin melatih ulang atau mendistribusikan ulang data mentah wajib merujuk persyaratan lisensi pada [crowdhuman.org](https://www.crowdhuman.org/).
- **Artefak Turunan di Repository Ini:** Hanya statistik agregat (`reports/dataset_audit.json`), daftar hash MD5 tanpa piksel mentah (`reports/split_manifest.csv`), grafik agregat (`assets/plots/`), dan bobot model terlatih (`models/`) yang disimpan di GitHub.

## 3. Cara Memperoleh Kembali Dataset Asli
1. **Melalui Kaggle CLI (Identik dengan Notebook Eksperimen):**
   ```powershell
   pip install kaggle
   kaggle datasets download -d wafabila/day-61-dataset -p D:\datasets\day61 --unzip
   ```
2. **Melalui Situs Resmi CrowdHuman:**
   - Kunjungi [https://www.crowdhuman.org/](https://www.crowdhuman.org/), unduh arsip `CrowdHuman_train01.zip` hingga `CrowdHuman_val.zip` beserta `annotation_train.odgt` dan `annotation_val.odgt`, lalu konversi koordinat kotak orang ke format YOLO 1-kelas (`0 xc yc w h`).

## 4. Ringkasan Audit Kuantitatif (`2.500` Sampel Bersih)
- **Deduplikasi:** Pemeriksaan MD5 biner pada `2.500` kandidat menghasilkan `0` duplikat eksak dan `0` berkas korup.
- **Statistik Jumlah Orang per Gambar:** Mean **`6,87`**, Median **`6,0`**, Maksimum **`20`**.
- **Sebaran Pita Kepadatan:** `medium_6_15` (`1.502` gambar / `60,08%`), `small_1_5` (`966` gambar / `38,64%`), `large_16_plus` (`32` gambar / `1,28%`).

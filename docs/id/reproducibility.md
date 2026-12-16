# Panduan Reproduksibilitas, Backup & Pemulihan Bencana

## 1. Menjalankan Inferensi Tanpa Training Ulang
Model hasil pelatihan sudah tersedia dan terverifikasi di repository (`models/attendance_noface.onnx`). Untuk menjalankan ulang aplikasi dari clone bersih:

```powershell
git clone https://github.com/MENSTRUE/attendance-noface.git
Set-Location attendance-noface
pip install -r backendequirements.txt
pytest backend	ests -v

$env:PYTHONPATH = "$PWDackend"
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## 2. Verifikasi Integritas Artefak (SHA-256 Checksum)
Cocokkan hash SHA-256 berkas model lokal terhadap nilai resmi di `reports/artifact_manifest.json`:

```powershell
Get-FileHash modelsttendance_noface.onnx, models\yolov8n_finetuned.pt, models\model_metadata.json -Algorithm SHA256
```

Nilai referensi resmi:
- `models/attendance_noface.onnx`: `4D52B6333DA973FE4C0D7D8F756A813C37371FB8652CB386B7CD333714B5B3C4`
- `models/yolov8n_finetuned.pt`: `2D81F6E335C35BE4714C334C20B706E1BB1F6d752459403BC3F0D9337AA0581D`
- `models/model_metadata.json`: `EB39C19539CB5A03C173253924A5E4A4C1B7BB951C98FF74F0FB1736B148F8F5`

## 3. Reproduksi Pelatihan Ulang dari Nol
1. Unduh dataset `wafabila/day-61-dataset` ke `/kaggle/input/datasets/wafabila/day-61-dataset` (atau atur variabel lingkungan `DAY61_DATA` untuk path lokal).
2. Jalankan `notebooks/day61_attendance_noface.ipynb` dengan `CFG["seed"] = 42`.
3. Notebook otomatis menghasilkan ulang seluruh berkas di `models/`, `reports/`, `assets/plots/`, dan `assets/examples/`.

## 4. Strategi Backup & Disaster Recovery
- **Backup Kode & Artefak Terlatih:** Seluruh kode, laporan, dan bobot model (`< 13 MB` per berkas) tersimpan di GitHub (`https://github.com/MENSTRUE/attendance-noface.git`) pada branch `main` tanpa ketergantungan Git LFS eksternal.
- **Backup Dataset:** Simpan arsip `day-61-dataset` pada penyimpanan objek terpisah (mis. Google Drive / Kaggle Dataset / disk eksternal) dan verifikasi ulang jumlah pasangan gambar-label (`30.000` pasangan) sebelum pelatihan ulang.
- **Pemulihan Bencana (*Disaster Recovery*):** Jika mesin lokal rusak, lakukan `git clone` repository ini, instal `backend/requirements.txt`, verifikasi hash `models/attendance_noface.onnx`, dan jalankan `uvicorn`—waktu pemulihan penuh (*RTO*) di bawah 5 menit tanpa perlu GPU maupun pelatihan ulang.

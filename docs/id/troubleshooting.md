# Pemecahan Masalah (*Troubleshooting*)

## 1. `ModuleNotFoundError: No module named 'app'` saat menjalankan Uvicorn
- **Penyebab:** Direktori `backend/` belum ditambahkan ke `PYTHONPATH` saat menjalankan perintah dari root repository.
- **Solusi:**
  ```powershell
  $env:PYTHONPATH = "$PWDackend"
  uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
  ```

## 2. `ModuleNotFoundError: No module named 'onnx'` saat menjalankan `scripts/verify_repo.py`
- **Penyebab:** Backend inferensi utama hanya membutuhkan `onnxruntime`, sedangkan skrip audit menggunakan `onnx.checker` dari paket `onnx`.
- **Solusi:** Instal `pip install onnx`, lalu jalankan ulang `python scriptserify_repo.py`.

## 3. Port `8000` Sudah Digunakan (`Address already in use`)
- **Penyebab:** Proses Uvicorn sebelumnya masih aktif di latar belakang.
- **Solusi:** Cari PID proses di port `8000` lalu hentikan, atau jalankan pada port lain (mis. `--port 8001` dan sesuaikan proxy di `frontend/vite.config.ts`).

## 4. Terlalu Banyak atau Terlalu Sedikit Orang Terdeteksi di UI
- **Penyebab:** Ambang kepercayaan bawaan (`0,30`) terlalu ketat untuk ruangan yang sangat jauh atau terlalu longgar untuk latar belakang kompleks.
- **Solusi:** Geser slider **Confidence Threshold** ke `0,20–0,25` untuk meningkatkan sensitivitas pada barisan belakang, atau naikkan ke `0,40–0,50` untuk mengurangi *false positive*.

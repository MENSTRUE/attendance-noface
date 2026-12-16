# Panduan Deployment

## 1. Variabel Lingkungan (`.env.example`)
Salin `.env.example` menjadi `.env` dan sesuaikan nilai berikut bila diperlukan:
- `API_HOST=127.0.0.1` (`0.0.0.0` jika diekspos di jaringan lokal kampus)
- `API_PORT=8000`
- `MODEL_PATH=models/attendance_noface.onnx`
- `DEFAULT_CONF_THRESH=0.30`
- `DEFAULT_IOU_THRESH=0.50`
- `CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173,http://127.0.0.1:8000`

## 2. Deployment Single-Process (FastAPI Melayani Frontend Build)
```powershell
# 1. Build bundle produksi React ke frontend/dist/
Set-Location frontend
npm install
npm run build
Set-Location ..

# 2. Jalankan FastAPI (otomatis me-mount frontend/dist pada '/')
$env:PYTHONPATH = "$PWDackend"
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 3. Checklist Kesiapan Deployment
- [x] Inferensi berjalan di CPU tanpa ketergantungan CUDA (`CPUExecutionProvider`).
- [x] Tidak ada gambar unggahan pengguna yang disimpan ke disk server.
- [x] Validasi rentang parameter `conf_thresh` dan `iou_thresh` aktif (`HTTP 422`).
- [ ] Tambahkan autentikasi reverse-proxy (mis. Nginx + Basic Auth / OAuth2) sebelum membuka port `8000` ke jaringan publik.

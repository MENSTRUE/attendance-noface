# Reproducibility, Backup & Disaster Recovery Runbook

## 1. Running Inference Without Retraining
Pre-trained, verified artifacts are committed under `models/attendance_noface.onnx`. To reproduce the working application from a clean clone:

```powershell
git clone https://github.com/MENSTRUE/attendance-noface.git
Set-Location attendance-noface
pip install -r backendequirements.txt
pytest backend	ests -v

$env:PYTHONPATH = "$PWDackend"
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## 2. Artifact Checksum Verification (SHA-256)
Verify local model integrity against `reports/artifact_manifest.json`:

```powershell
Get-FileHash modelsttendance_noface.onnx, models\yolov8n_finetuned.pt, models\model_metadata.json -Algorithm SHA256
```

Reference checksums:
- `models/attendance_noface.onnx`: `4D52B6333DA973FE4C0D7D8F756A813C37371FB8652CB386B7CD333714B5B3C4`
- `models/yolov8n_finetuned.pt`: `2D81F6E335C35BE4714C334C20B706E1BB1F6D752459403BC3F0D9337AA0581D`
- `models/model_metadata.json`: `EB39C19539CB5A03C173253924A5E4A4C1B7BB951C98FF74F0FB1736B148F8F5`

## 3. Reproducing Training From Scratch
1. Download `wafabila/day-61-dataset` into `/kaggle/input/datasets/wafabila/day-61-dataset` (or override via `DAY61_DATA` environment variable).
2. Run all cells in `notebooks/day61_attendance_noface.ipynb` with `CFG["seed"] = 42`.
3. The notebook automatically regenerates `models/`, `reports/`, `assets/plots/`, and `assets/examples/`.

## 4. Backup & Disaster Recovery Strategy
- **Code & Model Backup:** All source code, evaluation reports, and model binaries (`< 13 MB` per file) reside on GitHub (`https://github.com/MENSTRUE/attendance-noface.git`, branch `main`) without external Git LFS dependencies.
- **Dataset Backup:** Maintain an offline archive of `day-61-dataset` on external storage or Kaggle Datasets and verify the `30,000` image-label pairs prior to retraining.
- **Disaster Recovery (RTO < 5 Minutes):** On a fresh workstation, clone the repository, install `backend/requirements.txt`, verify SHA-256 hashes, and start Uvicorn—no GPU or retraining is required to restore service.

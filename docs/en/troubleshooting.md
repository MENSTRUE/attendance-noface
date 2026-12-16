# Troubleshooting Guide

## 1. `ModuleNotFoundError: No module named 'app'` When Starting Uvicorn
- **Cause:** `backend/` is not on `PYTHONPATH` when launching Uvicorn from the repository root.
- **Fix:**
  ```powershell
  $env:PYTHONPATH = "$PWDackend"
  uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
  ```

## 2. `ModuleNotFoundError: No module named 'onnx'` When Running `scripts/verify_repo.py`
- **Cause:** The runtime backend only depends on `onnxruntime`, whereas `scripts/verify_repo.py` also imports `onnx` for `onnx.checker`.
- **Fix:** Run `pip install onnx`, then re-run `python scriptserify_repo.py`.

## 3. Port `8000` Already in Use
- **Cause:** A previous Uvicorn process is still bound to `127.0.0.1:8000`.
- **Fix:** Terminate the existing Python/Uvicorn process or pass `--port 8001` (updating `frontend/vite.config.ts` proxy if running dev mode).

## 4. Over-Counting or Under-Counting in Classroom Frames
- **Cause:** Default `conf_thresh = 0.30` may miss distant back-row students or pick up background objects.
- **Fix:** Lower **Confidence Threshold** to `0.20–0.25` for distant rows, or raise it to `0.40–0.50` to suppress false positives.

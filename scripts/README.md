# Scripts — Repository & Artifact Verification

- `verify_repo.py`: Audits required repository directories, enforces the absence of a `datasets/` directory, checks `reports/test_metrics.json` consistency, validates `models/attendance_noface.onnx` with `onnx.checker`, and runs a dummy `(1, 3, 640, 640)` forward pass in `onnxruntime` CPU.

## Usage
```powershell
pip install onnx onnxruntime numpy
python scriptserify_repo.py
```

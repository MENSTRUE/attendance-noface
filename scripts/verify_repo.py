import json
from pathlib import Path
import numpy as np
import onnx
import onnxruntime as ort

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_DIRS = [
    "notebooks", "models", "reports",
    "assets/plots", "assets/examples", "assets/diagrams",
    "backend", "frontend", "docs", "scripts",
]

for d in REQUIRED_DIRS:
    assert (ROOT / d).exists(), f"Missing required directory: {d}"
assert not (ROOT / "datasets").exists(), "datasets/ directory must not exist in repository!"

test_metrics = json.loads((ROOT / "reports" / "test_metrics.json").read_text(encoding="utf-8"))
assert test_metrics["champion_model"] == "yolov8n_finetuned"

onnx_path = ROOT / "models" / "attendance_noface.onnx"
onnx.checker.check_model(onnx.load(str(onnx_path)))
sess = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
dummy = np.zeros((1, 3, 640, 640), dtype=np.float32)
out = sess.run(None, {sess.get_inputs()[0].name: dummy})[0]
print(f"[PASS] Repo verified | Champion={test_metrics['champion_model']} | Test MAE={test_metrics['test_metrics']['count_mae']:.3f} | ONNX output={out.shape}")

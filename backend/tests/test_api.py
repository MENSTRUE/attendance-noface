import io
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from PIL import Image

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.main import app  # noqa: E402

client = TestClient(app)


def _dummy_jpeg_bytes(w: int = 320, h: int = 240) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (w, h), color=(180, 190, 200)).save(buf, format="JPEG")
    return buf.getvalue()


def test_health_endpoint():
    res = client.get("/api/health")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "ok"
    assert data["biometrics_stored"] is False


def test_metrics_endpoint():
    res = client.get("/api/metrics")
    assert res.status_code == 200
    assert "metadata" in res.json()


def test_count_validation_rejects_bad_threshold():
    res = client.post(
        "/api/count",
        files={"file": ("test.jpg", _dummy_jpeg_bytes(), "image/jpeg")},
        data={"conf_thresh": "1.5"},
    )
    assert res.status_code == 422


def test_count_and_csv_export():
    model_file = BACKEND_DIR.parent / "models" / "attendance_noface.onnx"
    if not model_file.exists():
        pytest.skip("ONNX model artifact not present yet")

    res = client.post(
        "/api/count",
        files={"file": ("room.jpg", _dummy_jpeg_bytes(), "image/jpeg")},
        data={"room_name": "Lab 01", "conf_thresh": "0.30", "privacy_blur": "true"},
    )
    assert res.status_code == 200
    body = res.json()
    assert body["headcount"] >= 0
    assert body["biometrics_stored"] is False
    assert body["annotated_image_b64"].startswith("data:image/jpeg;base64,")

    csv_res = client.get("/api/logs/csv")
    assert csv_res.status_code == 200
    assert "Lab 01" in csv_res.text

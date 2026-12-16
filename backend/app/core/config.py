import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[3]
MODEL_PATH = Path(os.getenv("MODEL_PATH", ROOT_DIR / "models" / "attendance_noface.onnx"))
METADATA_PATH = Path(os.getenv("METADATA_PATH", ROOT_DIR / "models" / "model_metadata.json"))
TEST_METRICS_PATH = ROOT_DIR / "reports" / "test_metrics.json"
VAL_COMPARISON_PATH = ROOT_DIR / "reports" / "validation_comparison.csv"

IMG_SIZE = 640
DEFAULT_CONF_THRESH = float(os.getenv("DEFAULT_CONF_THRESH", "0.30"))
DEFAULT_IOU_THRESH = float(os.getenv("DEFAULT_IOU_THRESH", "0.50"))
CORS_ORIGINS = [o.strip() for o in os.getenv("CORS_ORIGINS", "*").split(",") if o.strip()]

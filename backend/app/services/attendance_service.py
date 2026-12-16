import csv
import io
import json
import uuid
from datetime import datetime
from typing import Dict, List

from app.core.config import METADATA_PATH, TEST_METRICS_PATH, VAL_COMPARISON_PATH


class AttendanceService:
    def __init__(self) -> None:
        self._logs: List[Dict] = []

    def record_log(self, room: str, filename: str, headcount: int, density_band: str, privacy_blur: bool, latency_ms: float) -> Dict:
        entry = dict(
            id=str(uuid.uuid4())[:8],
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            room=room.strip() or "Default Room",
            filename=filename or "frame.jpg",
            headcount=int(headcount),
            density_band=density_band,
            privacy_blur=bool(privacy_blur),
            latency_ms=float(latency_ms),
        )
        self._logs.insert(0, entry)
        self._logs = self._logs[:100]
        return entry

    def get_logs(self) -> List[Dict]:
        return list(self._logs)

    def clear_logs(self) -> None:
        self._logs.clear()

    def export_csv(self) -> str:
        output = io.StringIO()
        writer = csv.DictWriter(
            output,
            fieldnames=["id", "timestamp", "room", "filename", "headcount", "density_band", "privacy_blur", "latency_ms"],
        )
        writer.writeheader()
        for row in self._logs:
            writer.writerow(row)
        return output.getvalue()

    @staticmethod
    def get_benchmark_reports() -> Dict:
        meta = json.loads(METADATA_PATH.read_text(encoding="utf-8")) if METADATA_PATH.exists() else {}
        test_m = json.loads(TEST_METRICS_PATH.read_text(encoding="utf-8")) if TEST_METRICS_PATH.exists() else {}
        val_csv = VAL_COMPARISON_PATH.read_text(encoding="utf-8") if VAL_COMPARISON_PATH.exists() else ""
        return dict(metadata=meta, test_metrics=test_m, validation_csv=val_csv)


attendance_service = AttendanceService()

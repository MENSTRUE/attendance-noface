from typing import List
from pydantic import BaseModel, Field


class DetectionBox(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float
    confidence: float


class AttendanceLogEntry(BaseModel):
    id: str
    timestamp: str
    room: str
    filename: str
    headcount: int
    density_band: str
    privacy_blur: bool
    latency_ms: float


class CountResponse(BaseModel):
    headcount: int = Field(..., ge=0)
    density_band: str
    privacy_blur_applied: bool
    biometrics_stored: bool = False
    latency_ms: float
    conf_thresh: float
    iou_thresh: float
    detections: List[DetectionBox]
    annotated_image_b64: str
    log: AttendanceLogEntry
    logs: List[AttendanceLogEntry]


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    model_path: str
    privacy_mode: str
    biometrics_stored: bool = False

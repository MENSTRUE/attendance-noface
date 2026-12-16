import io
import numpy as np
from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from fastapi.responses import StreamingResponse
from PIL import Image

from app.core.config import DEFAULT_CONF_THRESH, DEFAULT_IOU_THRESH, MODEL_PATH
from app.inference.onnx_detector import detector
from app.schemas.attendance import CountResponse, HealthResponse
from app.services.attendance_service import attendance_service

router = APIRouter(prefix="/api", tags=["attendance"])


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return HealthResponse(
        status="ok",
        model_loaded=detector.is_loaded(),
        model_path=str(MODEL_PATH.name),
        privacy_mode="anonymous_headcount_no_face_recognition",
        biometrics_stored=False,
    )


@router.get("/metrics")
def get_metrics():
    return attendance_service.get_benchmark_reports()


@router.get("/logs")
def get_logs():
    return dict(logs=attendance_service.get_logs())


@router.delete("/logs")
def clear_logs():
    attendance_service.clear_logs()
    return dict(cleared=True)


@router.get("/logs/csv")
def export_logs_csv():
    csv_text = attendance_service.export_csv()
    return StreamingResponse(
        io.StringIO(csv_text),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=attendance_noface_log.csv"},
    )


@router.post("/count", response_model=CountResponse)
async def count_attendees(
    file: UploadFile = File(...),
    room_name: str = Form("Lecture Hall A-101"),
    conf_thresh: float = Form(DEFAULT_CONF_THRESH),
    iou_thresh: float = Form(DEFAULT_IOU_THRESH),
    privacy_blur: bool = Form(True),
) -> CountResponse:
    if not (0.05 <= conf_thresh <= 0.95):
        raise HTTPException(status_code=422, detail="conf_thresh must be between 0.05 and 0.95")
    if not (0.10 <= iou_thresh <= 0.95):
        raise HTTPException(status_code=422, detail="iou_thresh must be between 0.10 and 0.95")

    raw_bytes = await file.read()
    if not raw_bytes:
        raise HTTPException(status_code=400, detail="Empty file uploaded.")

    try:
        pil_im = Image.open(io.BytesIO(raw_bytes)).convert("RGB")
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Invalid image format: {exc}")

    rgb = np.asarray(pil_im, dtype=np.uint8)
    try:
        result = detector.predict(rgb, conf_thresh=conf_thresh, iou_thresh=iou_thresh, privacy_blur=privacy_blur)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc))

    log_entry = attendance_service.record_log(
        room=room_name,
        filename=file.filename or "upload.jpg",
        headcount=result["headcount"],
        density_band=result["density_band"],
        privacy_blur=privacy_blur,
        latency_ms=result["latency_ms"],
    )
    return CountResponse(**result, log=log_entry, logs=attendance_service.get_logs())

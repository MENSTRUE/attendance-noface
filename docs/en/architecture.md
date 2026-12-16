# System Architecture — Attendance NoFace (Day 61)
1. **Frame Ingestion:** Users submit a classroom or event frame via the React dashboard or `POST /api/count`.
2. **Preprocessing:** Images are letterbox-resized to `640x640` (`114, 114, 114` pad) and scaled to `[0.0, 1.0]` NCHW `float32`.
3. **ONNX Runtime Inference:** `models/attendance_noface.onnx` (`yolov8n_finetuned`) executes locally on CPU via `CPUExecutionProvider`.
4. **NMS & Head Privacy Blur:** OpenCV NMS (`IoU=0.50`, `conf=0.30`) filters person boxes, and the top 30% region of each box is blurred via `GaussianBlur`.
5. **Biometric-Free Logging:** Only aggregate headcount, density band, and inference latency are recorded for CSV export.

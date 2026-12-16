# Model Card — Attendance NoFace (`yolov8n_finetuned` ONNX)

## 1. Model Details
- **Name & Version:** `attendance_noface.onnx` v1.0.0 (`yolov8n_finetuned`)
- **Architecture:** Ultralytics YOLOv8n (`73` fused layers, `3,132,707` parameters, `8.6 GFLOPs`)
- **Export Formats:** ONNX Opset 17 (`12.16 MB`) + PyTorch `.pt` (`6.19 MB`)
- **SHA-256 (`attendance_noface.onnx`):** `4d52b6333da973fe4c0d7d8f756a813c37371fb8652cb386b7cd333714b5b3c4`

## 2. Intended Use & Out-of-Scope
- **Intended Use:** Anonymous occupancy and headcount estimation in classrooms, lecture halls, laboratories, and event venues from single frames.
- **Out-of-Scope / Prohibited Use:** Facial recognition, individual student identity matching, continuous biometric surveillance, or automated disciplinary/academic grading decisions without human oversight.

## 3. Training & Evaluation Data
- Trained on `1,800` CrowdHuman images (`crowdhuman_yolo_15k`), selected on `350` validation images, and evaluated once on `350` held-out test images (`2,421` person instances).

## 4. Held-Out Test Performance Summary
- **Count MAE:** `0.791` (`95% CI: 0.677–0.924`) · **Count RMSE:** `1.528` · **Count $R^2$:** `0.823`
- **Within-±2 Accuracy:** `90.6%` (`94.8%` on `1–5` persons; `88.1%` on `6–15` persons; `80.0%` on `16+` persons)
- **mAP50:** `0.9562` · **mAP50-95:** `0.8740`

## 5. Privacy & Safety Safeguards
- Detects generic `person` presence without extracting facial embeddings or biometric templates.
- The serving layer blurs the upper 30% of every detected box via `GaussianBlur` and processes uploaded frames strictly in RAM.

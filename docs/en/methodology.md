# Methodology & Processing Pipeline

## 1. Task Formulation (Single-Class Anonymous Detection)
Original CrowdHuman annotations distinguish visible, full-body, and head regions. To count room occupancy once per individual without facial biometrics, all valid boxes were consolidated into a single class **`0: person`** with normalized coordinates `(xc, yc, w, h) in [0, 1]`.

## 2. Stratified Data Splitting
To preserve crowd density proportions across splits, the `2,500` clean images were partitioned via stratified `train_test_split` (`seed = 42`) on `density_band`:
- **Train:** `1,800` images (`72%`)
- **Validation:** `350` images (`14%`)
- **Held-Out Test:** `350` images (`14%`)

## 3. Preprocessing & Augmentation
- **Training:** Ultralytics standard augmentations (`mosaic=1.0` disabled for the final 10 epochs, `fliplr=0.5`, `hsv_h=0.015`, `hsv_s=0.7`, `hsv_v=0.4`, plus lightweight Albumentations `Blur`, `MedianBlur`, `ToGray`, and `CLAHE` at `p=0.01`).
- **Deterministic Inference:** Input frames are aspect-ratio preserved letterbox-resized to `640x640` with RGB padding `(114, 114, 114)`, transposed to NCHW `float32`, and scaled to `[0.0, 1.0]`.

## 4. Model Architecture & Privacy Post-Processing
1. **Detection:** `YOLOv8n` (`3,132,707` fused parameters, `8.6 GFLOPs`) outputs `8,400` candidate boxes per frame.
2. **Filtering:** Confidence thresholding (`conf_thresh = 0.30`) followed by OpenCV Non-Maximum Suppression (`iou_thresh = 0.50`).
3. **30% Head Privacy Blur:** For every retained box `(x1, y1, x2, y2)`, the upper region from `y1` to `y1 + max(8, int((y2 - y1) * 0.30))` is blurred via `cv2.GaussianBlur(..., (21, 21), 0)` prior to preview encoding.

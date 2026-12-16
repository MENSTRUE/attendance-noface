# Models — Model Registry & Inference Contract

## Registered Artifacts
| File | Format | Size | SHA-256 | Role |
|---|---|---:|---|---|
| `attendance_noface.onnx` | ONNX (Opset 17) | `12.746.235 bytes` (`12,16 MB`) | `4d52b6333da973fe4c0d7d8f756a813c37371fb8652cb386b7cd333714b5b3c4` | Primary CPU inference model served by FastAPI |
| `yolov8n_finetuned.pt` | PyTorch Checkpoint | `6.493.890 bytes` (`6,19 MB`) | `2d81f6e335c35be4714c334c20b706e1bb1f6d752459403bc3f0d9337aa0581d` | Stripped champion weights from 12-epoch fine-tuning |
| `model_metadata.json` | JSON Metadata | `583 bytes` | `eb39c19539cb5a03c173253924a5e4a4c1b7bb951c98ff74f0fb1736b148f8f5` | Input shape, thresholds, class mapping, and ONNX validation record |

## Preprocessing & Postprocessing Recipe
1. **Input:** RGB image resized via aspect-preserving letterbox to `640x640` with padding `(114, 114, 114)`, transposed to NCHW `(1, 3, 640, 640)`, and scaled to `float32` in `[0.0, 1.0]`.
2. **Forward Pass:** Run `onnxruntime.InferenceSession("models/attendance_noface.onnx", providers=["CPUExecutionProvider"])` with input key `"images"` to obtain `"output0"` of shape `(1, 5, 8400)`.
3. **Postprocessing:** Filter candidates with `confidence >= 0.30`, rescale coordinates back to original image dimensions, apply OpenCV NMS (`iou_thresh = 0.50`), and blur the top 30% height of each box (`cv2.GaussianBlur`) for facial privacy.

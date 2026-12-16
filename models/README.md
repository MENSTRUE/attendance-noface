# Models
- `attendance_noface.onnx` (`12.16 MB`, ONNX opset 17): Champion `yolov8n_finetuned` exported from PyTorch (`input: images [1, 3, 640, 640] float32`, `output: output0 [1, 5, 8400]`, verified with `onnx.checker` and `onnxruntime` CPU at `101.6 ms` median latency).
- `yolov8n_finetuned.pt` (`6.2 MB`): Stripped PyTorch checkpoint trained for 12 epochs on CrowdHuman single-class `0: person`.
- `model_metadata.json`: Inference thresholds (`conf_thresh=0.30`, `iou_thresh=0.50`), class mapping, and privacy mode spec.

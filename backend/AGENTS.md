# AGENTS.md — Backend Rules

- Keep inference strictly stateless and biometric-free; never persist uploaded raw images to disk.
- Do not change ONNX input/output tensor names (`images` -> `output0` shape `[1, 5, 8400]`) without updating `app/inference/onnx_detector.py` and `models/model_metadata.json`.
- Run `pytest backend/tests -v` after any modification.

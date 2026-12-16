# Limitations & Claim Boundaries

## 1. Technical & Research Limitations
1. **Small Dense-Crowd Test Sample (`large_16_plus`):** Only `5` test images fall into the `16+` persons category, yielding wider uncertainty (`MAE = 1.400`, signed bias `-1.400`) than `small_1_5` (`n=135`) and `medium_6_15` (`n=210`).
2. **Undercounting Bias in Occluded Rows:** Back-row individuals who are heavily occluded occasionally fall below `conf_thresh = 0.30`, causing minor undercounting.
3. **30% Top-Region Blur Heuristic:** Blurring the top 30% of each bounding box assumes upright standing or seated posture; bent or reclining poses may shift head position outside the blurred zone.
4. **Domain Shift:** Trained on static CrowdHuman photos; low-light classrooms or ceiling fisheye lenses may reduce recall.

## 2. Claim Boundaries
- **Implemented & Verified:** Single-class person detection on static frames, `Test Count MAE = 0.791`, valid ONNX CPU export, `pytest`-verified FastAPI endpoints, and live React UI execution on a real lecture hall photo.
- **Not Claimed:** Individual student identification, biometric face matching, or multi-frame CCTV stream deduplication.

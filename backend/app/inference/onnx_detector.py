import base64
import io
import time
from typing import Dict, List, Optional, Tuple

import cv2
import numpy as np
import onnxruntime as ort
from PIL import Image

from app.core.config import IMG_SIZE, MODEL_PATH


class OnnxAttendanceDetector:
    def __init__(self) -> None:
        self._session: Optional[ort.InferenceSession] = None
        self._input_name: str = "images"

    def is_loaded(self) -> bool:
        return self._session is not None or MODEL_PATH.exists()

    def _get_session(self) -> ort.InferenceSession:
        if self._session is None:
            if not MODEL_PATH.exists():
                raise FileNotFoundError(f"ONNX model not found at {MODEL_PATH}")
            self._session = ort.InferenceSession(str(MODEL_PATH), providers=["CPUExecutionProvider"])
            self._input_name = self._session.get_inputs()[0].name
        return self._session

    @staticmethod
    def _letterbox(im: np.ndarray, new_shape: int = IMG_SIZE, color=(114, 114, 114)) -> Tuple[np.ndarray, float, Tuple[float, float]]:
        h, w = im.shape[:2]
        r = min(new_shape / h, new_shape / w)
        new_unpad = (int(round(w * r)), int(round(h * r)))
        dw, dh = (new_shape - new_unpad[0]) / 2.0, (new_shape - new_unpad[1]) / 2.0
        if (w, h) != new_unpad:
            im = cv2.resize(im, new_unpad, interpolation=cv2.INTER_LINEAR)
        top, bottom = int(round(dh - 0.1)), int(round(dh + 0.1))
        left, right = int(round(dw - 0.1)), int(round(dw + 0.1))
        im = cv2.copyMakeBorder(im, top, bottom, left, right, cv2.BORDER_CONSTANT, value=color)
        return im, r, (dw, dh)

    @staticmethod
    def _density_band(count: int) -> str:
        if count <= 5:
            return "small_1_5"
        if count <= 15:
            return "medium_6_15"
        return "large_16_plus"

    def predict(
        self,
        rgb: np.ndarray,
        conf_thresh: float = 0.30,
        iou_thresh: float = 0.50,
        privacy_blur: bool = True,
    ) -> Dict:
        sess = self._get_session()
        t0 = time.perf_counter()
        orig_h, orig_w = rgb.shape[:2]

        lb_img, ratio, (dw, dh) = self._letterbox(rgb, IMG_SIZE)
        blob = np.expand_dims(lb_img.transpose(2, 0, 1).astype(np.float32) / 255.0, axis=0)

        raw_out = sess.run(None, {self._input_name: blob})[0]
        preds = np.squeeze(raw_out, axis=0).T

        scores = preds[:, 4]
        preds = preds[scores >= conf_thresh]

        boxes_xywh: List[List[int]] = []
        boxes_xyxy: List[List[float]] = []
        for xc, yc, bw, bh, sc in preds:
            x1 = max(0.0, min(float(orig_w), (xc - bw / 2.0 - dw) / ratio))
            y1 = max(0.0, min(float(orig_h), (yc - bh / 2.0 - dh) / ratio))
            x2 = max(0.0, min(float(orig_w), (xc + bw / 2.0 - dw) / ratio))
            y2 = max(0.0, min(float(orig_h), (yc + bh / 2.0 - dh) / ratio))
            if x2 > x1 and y2 > y1:
                boxes_xywh.append([int(x1), int(y1), int(x2 - x1), int(y2 - y1)])
                boxes_xyxy.append([x1, y1, x2, y2, float(sc)])

        detections: List[Dict] = []
        if boxes_xywh:
            idxs = cv2.dnn.NMSBoxes(boxes_xywh, [b[4] for b in boxes_xyxy], conf_thresh, iou_thresh)
            if len(idxs) > 0:
                for idx in np.array(idxs).flatten():
                    x1, y1, x2, y2, sc = boxes_xyxy[idx]
                    detections.append(
                        dict(
                            x1=round(x1, 1),
                            y1=round(y1, 1),
                            x2=round(x2, 1),
                            y2=round(y2, 1),
                            confidence=round(sc, 3),
                        )
                    )

        vis = rgb.copy()
        for det in detections:
            x1, y1, x2, y2 = int(det["x1"]), int(det["y1"]), int(det["x2"]), int(det["y2"])
            if privacy_blur:
                head_y2 = y1 + max(8, int((y2 - y1) * 0.30))
                if head_y2 > y1 and x2 > x1:
                    roi = vis[y1:head_y2, x1:x2]
                    vis[y1:head_y2, x1:x2] = cv2.GaussianBlur(roi, (21, 21), 0)
            cv2.rectangle(vis, (x1, y1), (x2, y2), (34, 211, 238), 2)

        latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        buf = io.BytesIO()
        Image.fromarray(vis).save(buf, format="JPEG", quality=88)
        b64_img = base64.b64encode(buf.getvalue()).decode("utf-8")

        headcount = len(detections)
        return dict(
            headcount=headcount,
            density_band=self._density_band(headcount),
            privacy_blur_applied=privacy_blur,
            biometrics_stored=False,
            latency_ms=latency_ms,
            conf_thresh=conf_thresh,
            iou_thresh=iou_thresh,
            detections=detections,
            annotated_image_b64=f"data:image/jpeg;base64,{b64_img}",
        )


detector = OnnxAttendanceDetector()

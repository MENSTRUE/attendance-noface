export interface DetectionBox {
  x1: number;
  y1: number;
  x2: number;
  y2: number;
  confidence: number;
}

export interface AttendanceLogEntry {
  id: string;
  timestamp: string;
  room: string;
  filename: string;
  headcount: number;
  density_band: string;
  privacy_blur: boolean;
  latency_ms: number;
}

export interface CountResponse {
  headcount: number;
  density_band: string;
  privacy_blur_applied: boolean;
  biometrics_stored: boolean;
  latency_ms: number;
  conf_thresh: number;
  iou_thresh: number;
  detections: DetectionBox[];
  annotated_image_b64: string;
  log: AttendanceLogEntry;
  logs: AttendanceLogEntry[];
}

import { AttendanceLogEntry, CountResponse } from '../types/attendance';

export async function checkHealth() {
  const res = await fetch('/api/health');
  if (!res.ok) throw new Error('Backend health check failed');
  return res.json();
}

export async function runAttendanceCount(params: {
  file: File;
  roomName: string;
  confThresh: number;
  iouThresh: number;
  privacyBlur: boolean;
}): Promise<CountResponse> {
  const fd = new FormData();
  fd.append('file', params.file);
  fd.append('room_name', params.roomName);
  fd.append('conf_thresh', String(params.confThresh));
  fd.append('iou_thresh', String(params.iouThresh));
  fd.append('privacy_blur', String(params.privacyBlur));

  const res = await fetch('/api/count', { method: 'POST', body: fd });
  const data = await res.json();
  if (!res.ok) throw new Error(data.detail || 'Inference failed');
  return data;
}

export async function fetchLogs(): Promise<AttendanceLogEntry[]> {
  const res = await fetch('/api/logs');
  if (!res.ok) return [];
  const data = await res.json();
  return data.logs || [];
}

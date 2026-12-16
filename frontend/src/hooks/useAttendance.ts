import { useEffect, useState } from 'react';
import { AttendanceLogEntry, CountResponse } from '../types/attendance';
import { checkHealth, fetchLogs, runAttendanceCount } from '../services/api';

export function useAttendance() {
  const [healthy, setHealthy] = useState<boolean>(false);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<CountResponse | null>(null);
  const [logs, setLogs] = useState<AttendanceLogEntry[]>([]);

  useEffect(() => {
    checkHealth().then((d) => setHealthy(Boolean(d.model_loaded))).catch(() => setHealthy(false));
    fetchLogs().then(setLogs).catch(() => {});
  }, []);

  async function submitFrame(params: {
    file: File;
    roomName: string;
    confThresh: number;
    iouThresh: number;
    privacyBlur: boolean;
  }) {
    setLoading(true);
    setError(null);
    try {
      const data = await runAttendanceCount(params);
      setResult(data);
      setLogs(data.logs);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error');
    } finally {
      setLoading(false);
    }
  }

  return { healthy, loading, error, result, logs, submitFrame };
}

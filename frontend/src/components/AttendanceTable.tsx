import React from 'react';
import { Download } from 'lucide-react';
import { AttendanceLogEntry } from '../types/attendance';

export const AttendanceTable: React.FC<{ logs: AttendanceLogEntry[] }> = ({ logs }) => (
  <section className="bg-slate-900 border border-slate-800 rounded-xl p-5">
    <div className="flex items-center justify-between mb-3">
      <h2 className="font-semibold text-slate-100">3. Anonymous Attendance Log (Zero Biometric IDs)</h2>
      <a
        href="/api/logs/csv"
        className="inline-flex items-center gap-1.5 text-xs bg-slate-800 hover:bg-slate-700 px-3 py-1.5 rounded-lg text-cyan-400 font-medium"
      >
        <Download className="w-3.5 h-3.5" /> Export CSV
      </a>
    </div>
    {logs.length === 0 ? (
      <p className="text-sm text-slate-500 py-4">No sessions recorded yet.</p>
    ) : (
      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="text-xs text-slate-400 border-b border-slate-800">
            <tr>
              <th className="py-2">Timestamp</th>
              <th>Room</th>
              <th>File</th>
              <th>Headcount</th>
              <th>Density</th>
              <th>Privacy Blur</th>
              <th>Latency</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800 text-slate-300">
            {logs.map((r) => (
              <tr key={r.id}>
                <td className="py-2 text-xs text-slate-400">{r.timestamp}</td>
                <td>{r.room}</td>
                <td className="text-xs text-slate-400">{r.filename}</td>
                <td className="font-bold text-cyan-400">{r.headcount}</td>
                <td>{r.density_band}</td>
                <td>{r.privacy_blur ? 'ON' : 'OFF'}</td>
                <td>{r.latency_ms} ms</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    )}
  </section>
);

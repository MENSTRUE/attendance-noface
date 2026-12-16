import React from 'react';

export const MetricsOverview: React.FC = () => (
  <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
    <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
      <p className="text-xs text-slate-400">Held-Out Test Count MAE</p>
      <p className="text-2xl font-bold text-emerald-400 mt-1">0.791</p>
      <p className="text-[11px] text-slate-500 mt-0.5">95% CI: 0.677–0.924</p>
    </div>
    <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
      <p className="text-xs text-slate-400">Detection mAP50</p>
      <p className="text-2xl font-bold text-cyan-400 mt-1">0.9562</p>
      <p className="text-[11px] text-slate-500 mt-0.5">mAP50-95: 0.874</p>
    </div>
    <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
      <p className="text-xs text-slate-400">Within ±2 Persons</p>
      <p className="text-2xl font-bold text-amber-400 mt-1">90.6%</p>
      <p className="text-[11px] text-slate-500 mt-0.5">94.8% on small rooms</p>
    </div>
    <div className="bg-slate-900 border border-slate-800 rounded-xl p-4">
      <p className="text-xs text-slate-400">Champion Architecture</p>
      <p className="text-lg font-bold text-slate-100 mt-1">YOLOv8n ONNX</p>
      <p className="text-[11px] text-slate-500 mt-0.5">12.16 MB · CPU Local</p>
    </div>
  </div>
);

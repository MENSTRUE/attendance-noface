import React from 'react';
import { CountResponse } from '../types/attendance';

export const PreviewCanvas: React.FC<{ result: CountResponse | null; error: string | null }> = ({ result, error }) => (
  <div className="lg:col-span-2 bg-slate-900 border border-slate-800 rounded-xl p-5 flex flex-col justify-between">
    <div className="flex flex-wrap items-center justify-between gap-2 mb-3">
      <h2 className="font-semibold text-slate-100">2. Privacy-Preserving Detection Output</h2>
      {result && (
        <div className="text-xs flex items-center gap-3">
          <span className="text-emerald-400 font-bold text-base">{result.headcount} Attendees</span>
          <span className="px-2 py-0.5 rounded bg-slate-800 text-slate-300">{result.density_band}</span>
          <span className="text-slate-400">{result.latency_ms} ms</span>
        </div>
      )}
    </div>
    {error && (
      <div className="mb-3 p-3 rounded-lg bg-rose-500/10 border border-rose-500/30 text-rose-300 text-sm">
        {error}
      </div>
    )}
    <div className="bg-slate-950 border border-slate-800 rounded-lg min-h-[340px] flex items-center justify-center overflow-hidden">
      {result ? (
        <img src={result.annotated_image_b64} alt="Annotated headcount" className="max-h-[440px] object-contain" />
      ) : (
        <p className="text-sm text-slate-500">Upload a classroom or event photo to run local ONNX counting.</p>
      )}
    </div>
  </div>
);

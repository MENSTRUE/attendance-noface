import React, { useState } from 'react';
import { Upload } from 'lucide-react';

interface Props {
  loading: boolean;
  onSubmit: (params: {
    file: File;
    roomName: string;
    confThresh: number;
    iouThresh: number;
    privacyBlur: boolean;
  }) => void;
}

export const UploadPanel: React.FC<Props> = ({ loading, onSubmit }) => {
  const [file, setFile] = useState<File | null>(null);
  const [roomName, setRoomName] = useState('Lecture Hall B-204');
  const [confThresh, setConfThresh] = useState(0.30);
  const [iouThresh, setIouThresh] = useState(0.50);
  const [privacyBlur, setPrivacyBlur] = useState(true);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) return;
    onSubmit({ file, roomName, confThresh, iouThresh, privacyBlur });
  };

  return (
    <form onSubmit={handleSubmit} className="bg-slate-900 border border-slate-800 rounded-xl p-5 space-y-4">
      <h2 className="font-semibold text-slate-100 flex items-center gap-2">
        <Upload className="w-4 h-4 text-cyan-400" />
        1. Room / Classroom Frame Input
      </h2>
      <div>
        <label className="block text-xs text-slate-400 mb-1">Room / Session Name</label>
        <input
          value={roomName}
          onChange={(e) => setRoomName(e.target.value)}
          className="w-full bg-slate-950 border border-slate-700 rounded-lg px-3 py-2 text-sm"
          required
        />
      </div>
      <div>
        <label className="block text-xs text-slate-400 mb-1">Frame Image (JPG / PNG / WEBP)</label>
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
          className="w-full text-sm text-slate-300 file:mr-3 file:py-1.5 file:px-3 file:rounded-lg file:border-0 file:bg-cyan-500 file:text-slate-950 file:font-semibold"
          required
        />
      </div>
      <div>
        <div className="flex justify-between text-xs text-slate-400 mb-1">
          <span>Confidence Threshold</span>
          <span>{confThresh.toFixed(2)}</span>
        </div>
        <input
          type="range"
          min={0.15}
          max={0.75}
          step={0.05}
          value={confThresh}
          onChange={(e) => setConfThresh(parseFloat(e.target.value))}
          className="w-full accent-cyan-400"
        />
      </div>
      <div>
        <div className="flex justify-between text-xs text-slate-400 mb-1">
          <span>NMS IoU Threshold</span>
          <span>{iouThresh.toFixed(2)}</span>
        </div>
        <input
          type="range"
          min={0.20}
          max={0.80}
          step={0.05}
          value={iouThresh}
          onChange={(e) => setIouThresh(parseFloat(e.target.value))}
          className="w-full accent-cyan-400"
        />
      </div>
      <label className="flex items-center gap-2 text-sm text-slate-300 cursor-pointer">
        <input
          type="checkbox"
          checked={privacyBlur}
          onChange={(e) => setPrivacyBlur(e.target.checked)}
          className="w-4 h-4 accent-cyan-400"
        />
        <span>Apply 30% Head Privacy Blur</span>
      </label>
      <button
        type="submit"
        disabled={!file || loading}
        className="w-full bg-cyan-500 hover:bg-cyan-400 disabled:opacity-40 text-slate-950 font-semibold py-2.5 rounded-lg transition"
      >
        {loading ? 'Running ONNX Inference...' : 'Count Anonymous Headcount'}
      </button>
    </form>
  );
};

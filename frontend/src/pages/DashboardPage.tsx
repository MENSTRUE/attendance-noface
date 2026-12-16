import React from 'react';
import { Navbar } from '../components/Navbar';
import { MetricsOverview } from '../components/MetricsOverview';
import { UploadPanel } from '../components/UploadPanel';
import { PreviewCanvas } from '../components/PreviewCanvas';
import { AttendanceTable } from '../components/AttendanceTable';
import { useAttendance } from '../hooks/useAttendance';

export const DashboardPage: React.FC = () => {
  const { healthy, loading, error, result, logs, submitFrame } = useAttendance();

  return (
    <div className="min-h-screen flex flex-col">
      <Navbar healthy={healthy} />
      <main className="max-w-6xl w-full mx-auto p-6 space-y-6 flex-1">
        <MetricsOverview />
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <UploadPanel loading={loading} onSubmit={submitFrame} />
          <PreviewCanvas result={result} error={error} />
        </div>
        <AttendanceTable logs={logs} />
      </main>
    </div>
  );
};

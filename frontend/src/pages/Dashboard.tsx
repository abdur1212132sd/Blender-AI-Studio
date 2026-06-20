import { ChatInterface } from '../components/ChatInterface';
import { Activity, Box, Cpu } from 'lucide-react';

export const Dashboard = () => {
  return (
    <div className="animate-fade">
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-bold mb-2">Workspace Dashboard</h1>
          <p className="text-sm" style={{ color: 'var(--text-muted)' }}>Welcome back to Blender AI Studio. All systems operational.</p>
        </div>
        <button className="btn btn-primary">
          <Box size={18} />
          New Scene Generation
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="glass-panel p-6">
          <div className="flex items-center gap-4 mb-4">
            <div className="p-3 rounded-lg" style={{ background: 'rgba(96, 165, 250, 0.1)', color: 'var(--accent)' }}>
              <Activity size={24} />
            </div>
            <div>
              <h3 className="font-medium">Active Tasks</h3>
              <p className="text-2xl font-bold">12</p>
            </div>
          </div>
        </div>
        <div className="glass-panel p-6">
          <div className="flex items-center gap-4 mb-4">
            <div className="p-3 rounded-lg" style={{ background: 'rgba(74, 222, 128, 0.1)', color: 'var(--primary)' }}>
              <Cpu size={24} />
            </div>
            <div>
              <h3 className="font-medium">Agents Running</h3>
              <p className="text-2xl font-bold">4 / 10</p>
            </div>
          </div>
        </div>
        <div className="glass-panel p-6">
          <div className="flex items-center gap-4 mb-4">
            <div className="p-3 rounded-lg" style={{ background: 'rgba(239, 68, 68, 0.1)', color: '#ef4444' }}>
              <Box size={24} />
            </div>
            <div>
              <h3 className="font-medium">Assets Generated</h3>
              <p className="text-2xl font-bold">1,248</p>
            </div>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 glass-panel p-6 flex items-center justify-center min-h-[400px]">
          <div className="text-center">
            <Box size={48} className="mx-auto mb-4" style={{ color: 'var(--border-glass)' }} />
            <p style={{ color: 'var(--text-muted)' }}>No active render preview.</p>
          </div>
        </div>
        <div className="lg:col-span-1">
          <ChatInterface />
        </div>
      </div>
    </div>
  );
};

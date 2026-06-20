import { UserCircle, Bell } from 'lucide-react';
import { useWebSocket } from '../hooks/useWebSocket';

export const Header = () => {
  const { isConnected } = useWebSocket('frontend-client-01');

  return (
    <header className="header">
      <div className="flex items-center gap-4">
        <h2 className="text-lg font-medium" style={{ color: 'var(--text-main)' }}>Workspace</h2>
        <span style={{ 
          fontSize: '0.8rem', 
          padding: '0.2rem 0.5rem', 
          borderRadius: '4px',
          background: isConnected ? 'rgba(74, 222, 128, 0.1)' : 'rgba(239, 68, 68, 0.1)',
          color: isConnected ? 'var(--primary)' : '#ef4444',
          border: `1px solid ${isConnected ? 'rgba(74, 222, 128, 0.2)' : 'rgba(239, 68, 68, 0.2)'}`
        }}>
          {isConnected ? 'WS Connected' : 'WS Disconnected'}
        </span>
      </div>

      <div className="flex items-center gap-4" style={{ color: 'var(--text-muted)' }}>
        <button className="hover:text-white transition-colors">
          <Bell size={20} />
        </button>
        <div className="flex items-center gap-2 cursor-pointer hover:text-white transition-colors">
          <UserCircle size={24} />
          <span className="text-sm font-medium">Admin User</span>
        </div>
      </div>
    </header>
  );
};

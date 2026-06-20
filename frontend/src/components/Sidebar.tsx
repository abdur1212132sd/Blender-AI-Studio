import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Settings, FolderOpen, TerminalSquare, Video } from 'lucide-react';

export const Sidebar = () => {
  return (
    <div className="sidebar">
      <div className="flex items-center gap-2 px-2 py-4 mb-4">
        <Video className="w-8 h-8 text-primary" style={{ color: 'var(--primary)' }} />
        <h1 className="text-xl font-bold text-gradient">AI Studio</h1>
      </div>
      
      <nav className="flex flex-col gap-2">
        <NavLink to="/" className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}>
          <LayoutDashboard size={20} />
          <span>Dashboard</span>
        </NavLink>
        <NavLink to="/projects" className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}>
          <FolderOpen size={20} />
          <span>Projects</span>
        </NavLink>
        <NavLink to="/console" className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}>
          <TerminalSquare size={20} />
          <span>Console</span>
        </NavLink>
        <NavLink to="/settings" className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}>
          <Settings size={20} />
          <span>Settings</span>
        </NavLink>
      </nav>

      <div className="mt-auto glass-panel p-4 animate-fade">
        <h3 className="text-sm font-semibold mb-2" style={{ color: 'var(--text-main)' }}>System Status</h3>
        <div className="flex items-center gap-2 text-sm" style={{ color: 'var(--primary)' }}>
          <div className="w-2 h-2 rounded-full" style={{ background: 'var(--primary)', boxShadow: '0 0 10px var(--primary)' }}></div>
          Agents Online
        </div>
      </div>
    </div>
  );
};

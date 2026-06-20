import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { Layout } from './components/Layout';
import { Dashboard } from './pages/Dashboard';

// Simple placeholder components for unbuilt pages
const Projects = () => <div className="animate-fade"><h1 className="text-3xl font-bold mb-4">Project Manager</h1><p className="text-muted">Loading projects from API...</p></div>;
const Console = () => <div className="animate-fade"><h1 className="text-3xl font-bold mb-4">System Console</h1><p className="text-muted">Connecting to agent runtime...</p></div>;
const Settings = () => <div className="animate-fade"><h1 className="text-3xl font-bold mb-4">Settings</h1><p className="text-muted">Loading configurations...</p></div>;

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Dashboard />} />
          <Route path="projects" element={<Projects />} />
          <Route path="console" element={<Console />} />
          <Route path="settings" element={<Settings />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;

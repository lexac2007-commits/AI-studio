import { useState, useEffect } from 'react';
import { useAppStore } from '../store/useAppStore';
import Sidebar from './components/Sidebar';
import ProjectList from './components/ProjectList';
import ProjectDetail from './components/ProjectDetail';
import AgentsView from './components/AgentsView';

function App() {
  const { currentView, currentProject, fetchProjects, fetchAgents } = useAppStore();
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const initialize = async () => {
      await fetchProjects();
      await fetchAgents();
      setIsLoading(false);
    };
    initialize();
  }, []);

  if (isLoading) {
    return (
      <div style={{ 
        display: 'flex', 
        justifyContent: 'center', 
        alignItems: 'center', 
        height: '100vh',
        background: '#0f0f1a'
      }}>
        <div style={{ textAlign: 'center' }}>
          <h1 style={{ fontSize: '48px', marginBottom: '20px' }}>🧠 AIStudio</h1>
          <p style={{ color: '#b8b8d1' }}>Loading your AI production team...</p>
        </div>
      </div>
    );
  }

  return (
    <div style={{ display: 'flex', height: '100vh', overflow: 'hidden' }}>
      <Sidebar />
      <main style={{ 
        flex: 1, 
        overflow: 'auto', 
        padding: '20px',
        background: '#0f0f1a'
      }}>
        {currentView === 'projects' && !currentProject && <ProjectList />}
        {currentView === 'projects' && currentProject && <ProjectDetail />}
        {currentView === 'agents' && <AgentsView />}
        {currentView === 'analytics' && (
          <div className="card">
            <h2>📊 Analytics Dashboard</h2>
            <p style={{ color: '#b8b8d1', marginTop: '10px' }}>
              Analytics features coming soon. Track your Reels performance here.
            </p>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;

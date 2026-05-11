import { useAppStore } from '../store/useAppStore';

const menuItems = [
  { id: 'projects', label: '📁 Projects', icon: '📁' },
  { id: 'agents', label: '👥 AI Team', icon: '👥' },
  { id: 'analytics', label: '📊 Analytics', icon: '📊' }
];

export default function Sidebar() {
  const { sidebarOpen, toggleSidebar, currentView, setCurrentView, setCurrentProject } = useAppStore();

  return (
    <>
      {/* Mobile toggle */}
      <button
        onClick={toggleSidebar}
        style={{
          position: 'fixed',
          top: '20px',
          left: '20px',
          zIndex: 1000,
          background: '#7c3aed',
          border: 'none',
          borderRadius: '8px',
          padding: '10px',
          cursor: 'pointer',
          color: 'white',
          display: 'none'
        }}
      >
        ☰
      </button>

      {/* Sidebar */}
      <aside style={{
        width: sidebarOpen ? '260px' : '0',
        background: '#1a1a2e',
        borderRight: '1px solid #333355',
        transition: 'width 0.3s ease',
        overflow: 'hidden',
        display: 'flex',
        flexDirection: 'column'
      }}>
        {/* Logo */}
        <div style={{
          padding: '24px 20px',
          borderBottom: '1px solid #333355'
        }}>
          <h1 style={{ fontSize: '24px', fontWeight: 'bold' }}>🧠 AIStudio</h1>
          <p style={{ fontSize: '12px', color: '#b8b8d1', marginTop: '4px' }}>
            AI Content Production
          </p>
        </div>

        {/* Navigation */}
        <nav style={{ flex: 1, padding: '20px 0' }}>
          {menuItems.map((item) => (
            <button
              key={item.id}
              onClick={() => {
                setCurrentView(item.id);
                if (item.id !== 'projects') {
                  setCurrentProject(null);
                }
              }}
              style={{
                width: '100%',
                padding: '14px 20px',
                background: currentView === item.id ? '#252542' : 'transparent',
                border: 'none',
                borderLeft: currentView === item.id ? '3px solid #7c3aed' : '3px solid transparent',
                color: currentView === item.id ? '#ffffff' : '#b8b8d1',
                textAlign: 'left',
                cursor: 'pointer',
                fontSize: '14px',
                fontWeight: currentView === item.id ? '600' : '400',
                transition: 'all 0.2s'
              }}
            >
              {item.label}
            </button>
          ))}
        </nav>

        {/* System status */}
        <div style={{
          padding: '20px',
          borderTop: '1px solid #333355',
          fontSize: '12px',
          color: '#b8b8d1'
        }}>
          <div style={{ marginBottom: '8px' }}>
            <span style={{ marginRight: '8px' }}>🟢</span>
            System Online
          </div>
          <div>
            <span style={{ marginRight: '8px' }}>🤖</span>
            Ollama Connected
          </div>
        </div>
      </aside>
    </>
  );
}

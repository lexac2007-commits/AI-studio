import { useState } from 'react';
import { useAppStore } from '../store/useAppStore';

const PIPELINE_STAGES = ['IDEA', 'SCRIPT', 'ART', 'MUSIC', 'PRODUCTION', 'POSTING', 'ANALYTICS'];

export default function ProjectList() {
  const { projects, createProject, setCurrentProject } = useAppStore();
  const [showNewProject, setShowNewProject] = useState(false);
  const [newProjectName, setNewProjectName] = useState('');
  const [newProjectDesc, setNewProjectDesc] = useState('');

  const handleCreateProject = async (e) => {
    e.preventDefault();
    if (!newProjectName.trim()) return;
    
    await createProject(newProjectName, newProjectDesc);
    setNewProjectName('');
    setNewProjectDesc('');
    setShowNewProject(false);
  };

  const getStageColor = (stage) => {
    const colors = {
      IDEA: '#7c3aed',
      SCRIPT: '#a855f7',
      ART: '#ec4899',
      MUSIC: '#f59e0b',
      PRODUCTION: '#10b981',
      POSTING: '#3b82f6',
      ANALYTICS: '#ef4444'
    };
    return colors[stage] || '#6b7280';
  };

  return (
    <div>
      {/* Header */}
      <div style={{ 
        display: 'flex', 
        justifyContent: 'space-between', 
        alignItems: 'center',
        marginBottom: '30px'
      }}>
        <div>
          <h2 style={{ fontSize: '28px', fontWeight: 'bold' }}>📁 Projects</h2>
          <p style={{ color: '#b8b8d1', marginTop: '4px' }}>
            Manage your Reels production pipeline
          </p>
        </div>
        <button
          onClick={() => setShowNewProject(!showNewProject)}
          className="btn btn-primary"
        >
          + New Project
        </button>
      </div>

      {/* New Project Form */}
      {showNewProject && (
        <div className="card" style={{ marginBottom: '20px' }}>
          <form onSubmit={handleCreateProject}>
            <h3 style={{ marginBottom: '16px' }}>Create New Project</h3>
            <input
              type="text"
              placeholder="Project name"
              value={newProjectName}
              onChange={(e) => setNewProjectName(e.target.value)}
              className="input"
              style={{ marginBottom: '12px' }}
              autoFocus
            />
            <textarea
              placeholder="Description (optional)"
              value={newProjectDesc}
              onChange={(e) => setNewProjectDesc(e.target.value)}
              className="input"
              style={{ marginBottom: '12px', minHeight: '80px', resize: 'vertical' }}
            />
            <div style={{ display: 'flex', gap: '10px' }}>
              <button type="submit" className="btn btn-primary">
                Create Project
              </button>
              <button
                type="button"
                onClick={() => setShowNewProject(false)}
                className="btn btn-secondary"
              >
                Cancel
              </button>
            </div>
          </form>
        </div>
      )}

      {/* Projects Grid */}
      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))',
        gap: '20px'
      }}>
        {projects.length === 0 ? (
          <div className="card" style={{ gridColumn: '1 / -1', textAlign: 'center', padding: '60px 20px' }}>
            <div style={{ fontSize: '48px', marginBottom: '16px' }}>🎬</div>
            <h3>No projects yet</h3>
            <p style={{ color: '#b8b8d1', marginTop: '8px' }}>
              Create your first Reels project to get started
            </p>
          </div>
        ) : (
          projects.map((project) => (
            <div
              key={project.id}
              className="card"
              style={{
                cursor: 'pointer',
                transition: 'transform 0.2s, border-color 0.2s'
              }}
              onClick={() => setCurrentProject(project)}
              onMouseEnter={(e) => {
                e.currentTarget.style.transform = 'translateY(-2px)';
                e.currentTarget.style.borderColor = '#7c3aed';
              }}
              onMouseLeave={(e) => {
                e.currentTarget.style.transform = 'translateY(0)';
                e.currentTarget.style.borderColor = '#333355';
              }}
            >
              <div style={{ 
                display: 'flex', 
                justifyContent: 'space-between', 
                alignItems: 'flex-start',
                marginBottom: '12px'
              }}>
                <h3 style={{ fontSize: '18px', fontWeight: '600' }}>{project.name}</h3>
                <span
                  className="badge badge-stage"
                  style={{ background: getStageColor(project.current_stage) }}
                >
                  {project.current_stage}
                </span>
              </div>
              <p style={{ 
                color: '#b8b8d1', 
                fontSize: '14px',
                marginBottom: '16px',
                overflow: 'hidden',
                textOverflow: 'ellipsis',
                display: '-webkit-box',
                WebkitLineClamp: 2,
                WebkitBoxOrient: 'vertical'
              }}>
                {project.description || 'No description'}
              </p>
              <div style={{ fontSize: '12px', color: '#6b7280' }}>
                Created: {new Date(project.created_at).toLocaleDateString()}
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

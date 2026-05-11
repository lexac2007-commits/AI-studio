import { useEffect } from 'react';
import { useAppStore } from '../store/useAppStore';

export default function AgentsView() {
  const { agents, fetchAgents } = useAppStore();

  useEffect(() => {
    fetchAgents();
  }, []);

  return (
    <div>
      <div style={{ marginBottom: '30px' }}>
        <h2 style={{ fontSize: '28px', fontWeight: 'bold' }}>👥 AI Team</h2>
        <p style={{ color: '#b8b8d1', marginTop: '4px' }}>
          Your virtual production team members
        </p>
      </div>

      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))',
        gap: '20px'
      }}>
        {agents.map((agent) => (
          <div
            key={agent.key}
            className="card"
            style={{
              position: 'relative',
              overflow: 'hidden'
            }}
          >
            <div style={{
              position: 'absolute',
              top: '-50px',
              right: '-50px',
              width: '100px',
              height: '100px',
              background: 'linear-gradient(135deg, rgba(124,58,237,0.2), rgba(168,85,247,0.2))',
              borderRadius: '50%'
            }} />
            
            <div style={{ 
              fontSize: '48px', 
              marginBottom: '16px',
              position: 'relative',
              zIndex: 1
            }}>
              {agent.emoji}
            </div>
            
            <h3 style={{ fontSize: '18px', fontWeight: '600', marginBottom: '4px' }}>
              {agent.name}
            </h3>
            
            <p style={{ 
              color: '#7c3aed', 
              fontSize: '13px', 
              fontWeight: '500',
              marginBottom: '12px'
            }}>
              {agent.role}
            </p>
            
            <div style={{ 
              display: 'inline-block',
              padding: '4px 12px',
              background: '#252542',
              borderRadius: '20px',
              fontSize: '11px',
              color: '#b8b8d1'
            }}>
              Stage: {agent.stage}
            </div>
            
            <div style={{ 
              marginTop: '16px', 
              paddingTop: '16px',
              borderTop: '1px solid #333355',
              fontSize: '13px',
              color: '#b8b8d1',
              lineHeight: '1.5'
            }}>
              {getAgentDescription(agent.key)}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

function getAgentDescription(agentKey) {
  const descriptions = {
    trend_hunter: 'Analyzes Instagram trends and generates viral content ideas',
    director: 'Creates detailed scripts with shot-by-shot instructions',
    art_director: 'Defines visual style, colors, and mood for your content',
    music_editor: 'Selects perfect music and sound effects for your Reels',
    instagram_manager: 'Handles posting, captions, hashtags, and analytics',
    it_specialist: 'Monitors system health and AI model availability',
    memory_manager: 'Stores your style preferences and successful patterns'
  };
  return descriptions[agentKey] || 'AI specialist';
}

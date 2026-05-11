import { useState, useEffect } from 'react';
import { useAppStore } from '../store/useAppStore';

const PIPELINE_STAGES = ['IDEA', 'SCRIPT', 'ART', 'MUSIC', 'PRODUCTION', 'POSTING', 'ANALYTICS'];

const AGENT_FOR_STAGE = {
  IDEA: 'trend_hunter',
  SCRIPT: 'director',
  ART: 'art_director',
  MUSIC: 'music_editor',
  PRODUCTION: 'director',
  POSTING: 'instagram_manager',
  ANALYTICS: 'instagram_manager'
};

const STAGE_EMOJIS = {
  IDEA: '🎯',
  SCRIPT: '🎬',
  ART: '🎨',
  MUSIC: '🎵',
  PRODUCTION: '🎬',
  POSTING: '📱',
  ANALYTICS: '📊'
};

export default function ProjectDetail() {
  const { 
    currentProject, 
    setCurrentProject, 
    messages, 
    fetchProjectMessages,
    generateAgentResponse,
    approveMessage,
    advanceStage
  } = useAppStore();
  
  const [userInput, setUserInput] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);
  const [pendingMessage, setPendingMessage] = useState(null);

  useEffect(() => {
    if (currentProject?.id) {
      fetchProjectMessages(currentProject.id);
    }
  }, [currentProject?.id]);

  const currentStage = currentProject?.current_stage || 'IDEA';
  const currentAgent = AGENT_FOR_STAGE[currentStage];
  const stageEmoji = STAGE_EMOJIS[currentStage];

  const handleGenerate = async () => {
    if (!userInput.trim() || !currentProject) return;
    
    setIsGenerating(true);
    try {
      const result = await generateAgentResponse(
        currentAgent,
        currentProject.id,
        userInput,
        ''
      );
      if (result) {
        setPendingMessage(result);
        setUserInput('');
      }
    } catch (error) {
      console.error('Error generating response:', error);
    } finally {
      setIsGenerating(false);
    }
  };

  const handleApprove = async (approved) => {
    if (!pendingMessage) return;
    
    try {
      await approveMessage(pendingMessage.message_id, approved);
      setPendingMessage(null);
      
      if (approved) {
        // Auto-advance to next stage after approval
        const currentIndex = PIPELINE_STAGES.indexOf(currentStage);
        if (currentIndex < PIPELINE_STAGES.length - 1) {
          // Optionally auto-advance
          // await advanceStage(currentProject.id, PIPELINE_STAGES[currentIndex + 1]);
        }
      }
    } catch (error) {
      console.error('Error approving message:', error);
    }
  };

  const handleAdvanceStage = async () => {
    const currentIndex = PIPELINE_STAGES.indexOf(currentStage);
    if (currentIndex < PIPELINE_STAGES.length - 1) {
      const nextStage = PIPELINE_STAGES[currentIndex + 1];
      await advanceStage(currentProject.id, nextStage);
    }
  };

  const getStatusBadgeClass = (status) => {
    switch (status) {
      case 'approved': return 'badge-approved';
      case 'rejected': return 'badge-rejected';
      default: return 'badge-pending';
    }
  };

  if (!currentProject) {
    return null;
  }

  return (
    <div style={{ maxWidth: '1200px', margin: '0 auto' }}>
      {/* Header */}
      <div style={{ 
        display: 'flex', 
        justifyContent: 'space-between', 
        alignItems: 'center',
        marginBottom: '24px'
      }}>
        <button
          onClick={() => setCurrentProject(null)}
          className="btn btn-secondary"
          style={{ marginRight: '16px' }}
        >
          ← Back
        </button>
        <div style={{ flex: 1 }}>
          <h2 style={{ fontSize: '24px', fontWeight: 'bold' }}>{currentProject.name}</h2>
          <p style={{ color: '#b8b8d1', fontSize: '14px' }}>{currentProject.description}</p>
        </div>
        <div style={{ textAlign: 'right' }}>
          <div style={{ fontSize: '12px', color: '#b8b8d1', marginBottom: '4px' }}>Current Stage</div>
          <span className="badge badge-stage" style={{ fontSize: '14px', padding: '6px 16px' }}>
            {stageEmoji} {currentStage}
          </span>
        </div>
      </div>

      {/* Pipeline Progress */}
      <div className="card" style={{ marginBottom: '24px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          {PIPELINE_STAGES.map((stage, index) => {
            const isActive = stage === currentStage;
            const isCompleted = PIPELINE_STAGES.indexOf(currentStage) > index;
            
            return (
              <div key={stage} style={{ display: 'flex', alignItems: 'center', flex: 1 }}>
                <div style={{
                  width: '40px',
                  height: '40px',
                  borderRadius: '50%',
                  background: isActive ? '#7c3aed' : isCompleted ? '#10b981' : '#333355',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontSize: '18px',
                  margin: '0 4px'
                }}>
                  {STAGE_EMOJIS[stage]}
                </div>
                {index < PIPELINE_STAGES.length - 1 && (
                  <div style={{
                    flex: 1,
                    height: '2px',
                    background: isCompleted ? '#10b981' : '#333355',
                    margin: '0 8px'
                  }} />
                )}
              </div>
            );
          })}
        </div>
        <div style={{ display: 'flex', justifyContent: 'space-between', marginTop: '8px' }}>
          {PIPELINE_STAGES.map((stage) => (
            <div key={stage} style={{ fontSize: '10px', color: '#b8b8d1', width: '40px', textAlign: 'center' }}>
              {stage}
            </div>
          ))}
        </div>
      </div>

      {/* Messages / Chat Area */}
      <div className="card" style={{ marginBottom: '24px', minHeight: '400px' }}>
        <h3 style={{ marginBottom: '16px' }}>
          {stageEmoji} {currentStage} — {currentAgent.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}
        </h3>
        
        <div style={{ maxHeight: '400px', overflowY: 'auto', marginBottom: '20px' }}>
          {messages.filter(m => m.stage === currentStage).length === 0 ? (
            <div style={{ textAlign: 'center', padding: '40px', color: '#b8b8d1' }}>
              <p>No messages yet. Start by describing what you need!</p>
            </div>
          ) : (
            messages.filter(m => m.stage === currentStage).map((msg) => (
              <div
                key={msg.id}
                style={{
                  padding: '16px',
                  background: '#252542',
                  borderRadius: '12px',
                  marginBottom: '12px'
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
                  <span style={{ fontWeight: '600' }}>{msg.agent_name}</span>
                  <span className={`badge ${getStatusBadgeClass(msg.status)}`}>
                    {msg.status}
                  </span>
                </div>
                <p style={{ whiteSpace: 'pre-wrap', lineHeight: '1.6' }}>{msg.content}</p>
                {msg.status === 'pending' && (
                  <div style={{ marginTop: '12px', display: 'flex', gap: '8px' }}>
                    <button
                      onClick={() => handleApprove(true)}
                      className="btn btn-primary"
                      style={{ padding: '6px 16px', fontSize: '13px' }}
                    >
                      ✓ Approve
                    </button>
                    <button
                      onClick={() => handleApprove(false)}
                      className="btn btn-secondary"
                      style={{ padding: '6px 16px', fontSize: '13px' }}
                    >
                      ✗ Reject
                    </button>
                  </div>
                )}
              </div>
            ))
          )}
          
          {isGenerating && (
            <div style={{ padding: '16px', background: '#252542', borderRadius: '12px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                <div style={{
                  width: '20px',
                  height: '20px',
                  border: '2px solid #7c3aed',
                  borderTopColor: 'transparent',
                  borderRadius: '50%',
                  animation: 'spin 1s linear infinite'
                }} />
                <span>AI is thinking...</span>
              </div>
            </div>
          )}
        </div>

        {/* Input Area */}
        <div style={{ display: 'flex', gap: '12px' }}>
          <input
            type="text"
            value={userInput}
            onChange={(e) => setUserInput(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleGenerate()}
            placeholder={`Ask ${currentAgent.replace('_', ' ')} for help...`}
            className="input"
            disabled={isGenerating}
          />
          <button
            onClick={handleGenerate}
            className="btn btn-primary"
            disabled={isGenerating || !userInput.trim()}
          >
            {isGenerating ? '...' : 'Generate'}
          </button>
        </div>
      </div>

      {/* Stage Navigation */}
      <div style={{ display: 'flex', justifyContent: 'space-between' }}>
        <button
          className="btn btn-secondary"
          disabled={PIPELINE_STAGES.indexOf(currentStage) === 0}
          onClick={() => {
            const currentIndex = PIPELINE_STAGES.indexOf(currentStage);
            if (currentIndex > 0) {
              advanceStage(currentProject.id, PIPELINE_STAGES[currentIndex - 1]);
            }
          }}
        >
          ← Previous Stage
        </button>
        <button
          className="btn btn-primary"
          disabled={PIPELINE_STAGES.indexOf(currentStage) === PIPELINE_STAGES.length - 1}
          onClick={handleAdvanceStage}
        >
          Next Stage →
        </button>
      </div>
    </div>
  );
}

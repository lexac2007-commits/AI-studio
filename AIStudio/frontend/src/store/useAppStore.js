import { create } from 'zustand';

const API_BASE_URL = 'http://localhost:8000';

export const useAppStore = create((set, get) => ({
  // Projects state
  projects: [],
  currentProject: null,
  
  // Agents state
  agents: [],
  
  // Messages state
  messages: [],
  
  // UI state
  sidebarOpen: true,
  currentView: 'projects',
  
  // Actions
  setProjects: (projects) => set({ projects }),
  
  setCurrentProject: (project) => set({ currentProject: project }),
  
  setAgents: (agents) => set({ agents }),
  
  setMessages: (messages) => set({ messages }),
  
  addMessage: (message) => set((state) => ({ 
    messages: [...state.messages, message] 
  })),
  
  toggleSidebar: () => set((state) => ({ 
    sidebarOpen: !state.sidebarOpen 
  })),
  
  setCurrentView: (view) => set({ currentView: view }),
  
  // Fetch functions
  fetchProjects: async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects`);
      const data = await response.json();
      set({ projects: data.projects || [] });
      return data;
    } catch (error) {
      console.error('Error fetching projects:', error);
      return { projects: [] };
    }
  },
  
  fetchAgents: async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/agents`);
      const data = await response.json();
      set({ agents: data.agents || [] });
      return data;
    } catch (error) {
      console.error('Error fetching agents:', error);
      return { agents: [] };
    }
  },
  
  fetchProjectMessages: async (projectId) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/${projectId}/messages`);
      const data = await response.json();
      set({ messages: data.messages || [] });
      return data;
    } catch (error) {
      console.error('Error fetching messages:', error);
      return { messages: [] };
    }
  },
  
  createProject: async (name, description = '') => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, description })
      });
      const data = await response.json();
      await get().fetchProjects();
      return data;
    } catch (error) {
      console.error('Error creating project:', error);
      return null;
    }
  },
  
  advanceStage: async (projectId, newStage) => {
    try {
      const response = await fetch(`${API_BASE_URL}/projects/${projectId}/advance-stage`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ project_id: projectId, new_stage: newStage })
      });
      const data = await response.json();
      await get().fetchProjects();
      return data;
    } catch (error) {
      console.error('Error advancing stage:', error);
      return null;
    }
  },
  
  approveMessage: async (messageId, approved, feedback = '') => {
    try {
      const response = await fetch(`${API_BASE_URL}/messages/${messageId}/approve`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message_id: messageId, approved, feedback })
      });
      const data = await response.json();
      await get().fetchProjectMessages(get().currentProject?.id);
      return data;
    } catch (error) {
      console.error('Error approving message:', error);
      return null;
    }
  },
  
  generateAgentResponse: async (agentType, projectId, userInput, context = '') => {
    try {
      const response = await fetch(`${API_BASE_URL}/agents/${agentType}/generate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          project_id: projectId, 
          user_input: userInput,
          context 
        })
      });
      const data = await response.json();
      await get().fetchProjectMessages(projectId);
      return data;
    } catch (error) {
      console.error('Error generating agent response:', error);
      return null;
    }
  }
}));

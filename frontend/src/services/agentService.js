import api from './api';

export const agentService = {
  // Send a message to the agent
  sendMessage: async (message, sessionId = null, contextMemories = 5) => {
    const response = await api.post('/agent/chat', {
      message,
      session_id: sessionId,
      context_memories: contextMemories,
    });
    return response.data;
  },

  // Reset agent session
  resetSession: async (sessionId) => {
    const response = await api.post(`/agent/reset/${sessionId}`);
    return response.data;
  },

  // Get agent status
  getStatus: async () => {
    const response = await api.get('/agent/status');
    return response.data;
  },

  // Get active sessions
  getSessions: async () => {
    const response = await api.get('/agent/sessions');
    return response.data;
  },

  // WebSocket connection
  createWebSocket: (sessionId) => {
    const wsUrl = process.env.REACT_APP_WEBSOCKET_URL || 'ws://localhost:8000/ws';
    return new WebSocket(`${wsUrl}?session_id=${sessionId}`);
  },
};
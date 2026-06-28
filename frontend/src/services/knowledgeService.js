import api from './api';

export const knowledgeService = {
  // Get knowledge graph for a memory
  getGraph: async (memoryId, depth = 2) => {
    const response = await api.get(`/knowledge/graph/${memoryId}`, {
      params: { depth },
    });
    return response.data;
  },

  // Create a knowledge node
  createNode: async (data) => {
    const response = await api.post('/knowledge/nodes', data);
    return response.data;
  },

  // Create a knowledge edge
  createEdge: async (data) => {
    const response = await api.post('/knowledge/edges', data);
    return response.data;
  },

  // Get a node by ID
  getNode: async (id) => {
    const response = await api.get(`/knowledge/nodes/${id}`);
    return response.data;
  },

  // Search knowledge graph
  search: async (query, nodeType = null, limit = 20) => {
    const response = await api.get('/knowledge/search', {
      params: { query, node_type: nodeType, limit },
    });
    return response.data;
  },

  // Extract knowledge from text
  extractKnowledge: async (content) => {
    const response = await api.post('/knowledge/extract', { content });
    return response.data;
  },

  // Delete a node
  deleteNode: async (id) => {
    const response = await api.delete(`/knowledge/nodes/${id}`);
    return response.data;
  },

  // Get knowledge stats
  getStats: async () => {
    const response = await api.get('/knowledge/stats');
    return response.data;
  },
};
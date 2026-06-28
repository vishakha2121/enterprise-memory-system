import api from './api';

export const memoryService = {
  // Get all memories with pagination
  getMemories: async (params = {}) => {
    const response = await api.get('/memories', { params });
    return response.data;
  },

  // Get a single memory by ID
  getMemory: async (id) => {
    const response = await api.get(`/memories/${id}`);
    return response.data;
  },

  // Create a new memory
  createMemory: async (data) => {
    const response = await api.post('/memories', data);
    return response.data;
  },

  // Update a memory
  updateMemory: async (id, data) => {
    const response = await api.put(`/memories/${id}`, data);
    return response.data;
  },

  // Delete a memory
  deleteMemory: async (id) => {
    const response = await api.delete(`/memories/${id}`);
    return response.data;
  },

  // Semantic search
  semanticSearch: async (query, limit = 10) => {
    const response = await api.get('/memories/search/semantic', {
      params: { query, limit },
    });
    return response.data;
  },

  // Get similar memories
  getSimilar: async (id, limit = 5) => {
    const response = await api.get(`/memories/similar/${id}`, {
      params: { limit },
    });
    return response.data;
  },

  // Compress a memory
  compressMemory: async (id) => {
    const response = await api.post(`/memories/${id}/compress`);
    return response.data;
  },

  // Get importance stats
  getImportanceStats: async () => {
    const response = await api.get('/memories/stats/importance');
    return response.data;
  },
};
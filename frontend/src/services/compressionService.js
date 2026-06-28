import api from './api';

export const compressionService = {
  // Run compression
  compressMemories: async (memoryIds = null, threshold = 10) => {
    const response = await api.post('/compression/compress', {
      memory_ids: memoryIds,
      threshold,
    });
    return response.data;
  },

  // Run forgetting
  forgetMemories: async (threshold = 30, importanceThreshold = 'low') => {
    const response = await api.post('/compression/forget', {
      threshold,
      importance_threshold: importanceThreshold,
    });
    return response.data;
  },

  // Get compression stats
  getStats: async () => {
    const response = await api.get('/compression/stats');
    return response.data;
  },

  // Analyze memory patterns
  analyzePatterns: async () => {
    const response = await api.post('/compression/analyze');
    return response.data;
  },

  // Generate summary for a memory
  generateSummary: async (memoryId) => {
    const response = await api.post(`/compression/summary/${memoryId}`);
    return response.data;
  },
};
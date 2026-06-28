export const isValidEmail = (email) => {
  const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return regex.test(email);
};

export const isValidPassword = (password) => {
  return password.length >= 8;
};

export const isValidUsername = (username) => {
  return username.length >= 3 && /^[a-zA-Z0-9_-]+$/.test(username);
};

export const isValidUrl = (url) => {
  try {
    new URL(url);
    return true;
  } catch {
    return false;
  }
};

export const isValidUUID = (uuid) => {
  const regex = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
  return regex.test(uuid);
};

export const validateMemoryContent = (content) => {
  if (!content || typeof content !== 'string') {
    return { valid: false, error: 'Content is required' };
  }
  if (content.length < 3) {
    return { valid: false, error: 'Content must be at least 3 characters' };
  }
  if (content.length > 10000) {
    return { valid: false, error: 'Content must be less than 10000 characters' };
  }
  return { valid: true };
};

export const validateMemoryImportance = (importance) => {
  const valid = ['low', 'medium', 'high', 'critical'];
  if (!importance || !valid.includes(importance)) {
    return { valid: false, error: 'Invalid importance level' };
  }
  return { valid: true };
};

export const validateCategory = (category) => {
  if (!category || typeof category !== 'string') {
    return { valid: false, error: 'Category is required' };
  }
  if (category.length > 50) {
    return { valid: false, error: 'Category must be less than 50 characters' };
  }
  return { valid: true };
};

export const validateMetadata = (metadata) => {
  if (!metadata || typeof metadata !== 'object') {
    return { valid: false, error: 'Metadata must be an object' };
  }
  try {
    JSON.stringify(metadata);
    return { valid: true };
  } catch {
    return { valid: false, error: 'Invalid metadata format' };
  }
};

export const validateSearchQuery = (query) => {
  if (!query || typeof query !== 'string') {
    return { valid: false, error: 'Search query is required' };
  }
  if (query.length > 200) {
    return { valid: false, error: 'Search query must be less than 200 characters' };
  }
  return { valid: true };
};

export const sanitizeInput = (input) => {
  if (!input || typeof input !== 'string') return '';
  return input
    .replace(/[<>]/g, '') // Remove < and >
    .replace(/&/g, '&amp;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;')
    .trim();
};
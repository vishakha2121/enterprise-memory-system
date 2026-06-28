export const API_ENDPOINTS = {
  MEMORIES: '/memories',
  KNOWLEDGE: '/knowledge',
  COMPRESSION: '/compression',
  AGENT: '/agent',
  AUTH: '/auth',
  USERS: '/users',
};

export const MEMORY_IMPORTANCE = {
  LOW: 'low',
  MEDIUM: 'medium',
  HIGH: 'high',
  CRITICAL: 'critical',
};

export const MEMORY_STATUS = {
  ACTIVE: 'active',
  COMPRESSED: 'compressed',
  ARCHIVED: 'archived',
  FORGOTTEN: 'forgotten',
};

export const CATEGORIES = [
  'general',
  'work',
  'personal',
  'learning',
  'project',
  'meeting',
  'idea',
  'task',
  'note',
];

export const IMPORTANCE_COLORS = {
  [MEMORY_IMPORTANCE.LOW]: '#10b981',
  [MEMORY_IMPORTANCE.MEDIUM]: '#f59e0b',
  [MEMORY_IMPORTANCE.HIGH]: '#f97316',
  [MEMORY_IMPORTANCE.CRITICAL]: '#ef4444',
};

export const IMPORTANCE_LABELS = {
  [MEMORY_IMPORTANCE.LOW]: 'Low',
  [MEMORY_IMPORTANCE.MEDIUM]: 'Medium',
  [MEMORY_IMPORTANCE.HIGH]: 'High',
  [MEMORY_IMPORTANCE.CRITICAL]: 'Critical',
};

export const STATUS_LABELS = {
  [MEMORY_STATUS.ACTIVE]: 'Active',
  [MEMORY_STATUS.COMPRESSED]: 'Compressed',
  [MEMORY_STATUS.ARCHIVED]: 'Archived',
  [MEMORY_STATUS.FORGOTTEN]: 'Forgotten',
};

export const STATUS_COLORS = {
  [MEMORY_STATUS.ACTIVE]: '#6366f1',
  [MEMORY_STATUS.COMPRESSED]: '#10b981',
  [MEMORY_STATUS.ARCHIVED]: '#f59e0b',
  [MEMORY_STATUS.FORGOTTEN]: '#94a3b8',
};

export const DEFAULT_PAGINATION = {
  limit: 20,
  offset: 0,
};

export const MAX_MEMORY_LENGTH = 10000;
export const MAX_SUMMARY_LENGTH = 1000;
export const DEFAULT_COMPRESSION_THRESHOLD = 10;
export const DEFAULT_FORGETTING_DAYS = 30;
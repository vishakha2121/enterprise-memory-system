import React, { createContext, useState, useContext, useEffect } from 'react';
import { useQuery } from 'react-query';
import { memoryService } from '../services/memoryService';

const AppContext = createContext();

export const useApp = () => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useApp must be used within AppProvider');
  }
  return context;
};

export const AppProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [settings, setSettings] = useState({
    theme: 'dark',
    compressionThreshold: 10,
    forgettingDays: 30,
  });
  const [stats, setStats] = useState({
    totalMemories: 0,
    compressedMemories: 0,
    compressionRate: 0,
    activeUsers: 1,
  });

  // Fetch stats
  const { refetch: fetchStats } = useQuery(
    ['appStats'],
    async () => {
      try {
        const importanceStats = await memoryService.getImportanceStats();
        const total = importanceStats.reduce((sum, item) => sum + item.count, 0);
        setStats(prev => ({
          ...prev,
          totalMemories: total,
          compressedMemories: Math.floor(total * 0.3), // Example calculation
          compressionRate: 30,
        }));
        return importanceStats;
      } catch (error) {
        console.error('Failed to fetch stats:', error);
        return [];
      }
    },
    {
      staleTime: 60000,
      refetchInterval: 120000,
    }
  );

  useEffect(() => {
    fetchStats();
  }, []);

  const updateSettings = (newSettings) => {
    setSettings(prev => ({ ...prev, ...newSettings }));
  };

  const logout = () => {
    setUser(null);
    localStorage.removeItem('access_token');
  };

  const value = {
    user,
    setUser,
    settings,
    updateSettings,
    stats,
    setStats,
    logout,
    fetchStats,
  };

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
};
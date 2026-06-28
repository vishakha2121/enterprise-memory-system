import React, { useEffect } from 'react';
import { motion } from 'framer-motion';
import { FiDatabase, FiCpu, FiCompress, FiUsers } from 'react-icons/fi';
import StatsCard from '../components/Dashboard/StatsCard';
import MemoryChart from '../components/Dashboard/MemoryChart';
import ActivityFeed from '../components/Dashboard/ActivityFeed';
import { useApp } from '../context/AppContext';
import { useMemory } from '../hooks/useMemory';

const DashboardPage = () => {
  const { stats, loading } = useApp();
  const { fetchMemories } = useMemory();

  useEffect(() => {
    fetchMemories();
  }, []);

  const statsData = [
    {
      title: 'Total Memories',
      value: stats?.totalMemories || 0,
      icon: FiDatabase,
      color: 'from-blue-500 to-cyan-500',
      change: '+12%',
    },
    {
      title: 'AI Agent Status',
      value: 'Active',
      icon: FiCpu,
      color: 'from-purple-500 to-pink-500',
      change: 'Online',
    },
    {
      title: 'Compression Rate',
      value: `${stats?.compressionRate || 0}%`,
      icon: FiCompress,
      color: 'from-green-500 to-emerald-500',
      change: '+5%',
    },
    {
      title: 'Active Users',
      value: stats?.activeUsers || 0,
      icon: FiUsers,
      color: 'from-orange-500 to-red-500',
      change: '+3',
    },
  ];

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="w-12 h-12 border-4 border-primary-500 border-t-transparent rounded-full animate-spin"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex justify-between items-center"
      >
        <div>
          <h1 className="text-3xl font-bold text-white">Dashboard</h1>
          <p className="text-gray-400 mt-1">Welcome back! Here's what's happening with your AI memory system.</p>
        </div>
        <button className="px-4 py-2 bg-primary-500 hover:bg-primary-600 rounded-lg text-white font-medium transition-colors">
          New Memory
        </button>
      </motion.div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {statsData.map((stat, index) => (
          <StatsCard key={index} {...stat} delay={index * 0.1} />
        ))}
      </div>

      {/* Charts and Activity */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <MemoryChart />
        </div>
        <div className="lg:col-span-1">
          <ActivityFeed />
        </div>
      </div>
    </div>
  );
};

export default DashboardPage;
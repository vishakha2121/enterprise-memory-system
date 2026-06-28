import React from 'react';
import { motion } from 'framer-motion';
import { 
  FiPieChart, 
  FiTrendingUp, 
  FiClock, 
  FiBarChart2,
  FiAlertTriangle
} from 'react-icons/fi';
import { useCompression } from '../../hooks/useCompression';
import LoadingSpinner from '../Common/LoadingSpinner';

const CompressionStats = () => {
  const { stats, loading } = useCompression();

  if (loading) {
    return <LoadingSpinner />;
  }

  const statsItems = [
    {
      label: 'Compression Rate',
      value: `${stats?.compressionRatio || 0}%`,
      icon: FiTrendingUp,
      color: 'text-green-400',
      bg: 'bg-green-500/20',
    },
    {
      label: 'Average Age',
      value: `${stats?.averageAge || 0} days`,
      icon: FiClock,
      color: 'text-blue-400',
      bg: 'bg-blue-500/20',
    },
    {
      label: 'Forgetting Rate',
      value: `${stats?.forgettingRate || 0}%`,
      icon: FiBarChart2,
      color: 'text-orange-400',
      bg: 'bg-orange-500/20',
    },
    {
      label: 'Critical Memories',
      value: stats?.criticalCount || 0,
      icon: FiAlertTriangle,
      color: 'text-red-400',
      bg: 'bg-red-500/20',
    },
  ];

  return (
    <div className="bg-dark-800 rounded-xl border border-dark-700 p-6 h-full">
      <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
        <FiPieChart className="w-5 h-5 text-primary-400" />
        Compression Analytics
      </h3>

      <div className="space-y-4">
        {statsItems.map((item, index) => (
          <motion.div
            key={index}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: index * 0.1 }}
            className="flex items-center justify-between p-3 bg-dark-700/50 rounded-lg"
          >
            <div className="flex items-center gap-3">
              <div className={`p-2 rounded-lg ${item.bg}`}>
                <item.icon className={`w-4 h-4 ${item.color}`} />
              </div>
              <span className="text-sm text-gray-400">{item.label}</span>
            </div>
            <span className="text-lg font-semibold text-white">{item.value}</span>
          </motion.div>
        ))}
      </div>

      <div className="mt-6 p-3 bg-dark-700/50 rounded-lg">
        <div className="flex justify-between text-sm">
          <span className="text-gray-400">Efficiency Score</span>
          <span className="text-primary-400 font-semibold">
            {stats?.efficiencyScore || 0}%
          </span>
        </div>
        <div className="w-full h-2 bg-dark-600 rounded-full mt-2 overflow-hidden">
          <motion.div
            initial={{ width: 0 }}
            animate={{ width: `${stats?.efficiencyScore || 0}%` }}
            transition={{ duration: 1, ease: 'easeOut' }}
            className="h-full bg-gradient-to-r from-primary-500 to-purple-500 rounded-full"
          />
        </div>
      </div>
    </div>
  );
};

export default CompressionStats;
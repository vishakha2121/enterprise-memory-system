import React from 'react';
import { motion } from 'framer-motion';
import { FiCheckCircle, FiAlertCircle, FiCpu, FiClock } from 'react-icons/fi';
import { useAgent } from '../../hooks/useAgent';

const AgentStatus = () => {
  const { isConnected, sessionId, stats } = useAgent();

  const statusItems = [
    {
      label: 'Status',
      value: isConnected ? 'Online' : 'Offline',
      icon: isConnected ? FiCheckCircle : FiAlertCircle,
      color: isConnected ? 'text-green-400' : 'text-red-400',
    },
    {
      label: 'Session',
      value: sessionId ? sessionId.slice(0, 8) : 'N/A',
      icon: FiCpu,
      color: 'text-blue-400',
    },
    {
      label: 'Messages',
      value: stats?.messageCount || 0,
      icon: FiClock,
      color: 'text-purple-400',
    },
  ];

  return (
    <div className="flex items-center gap-4">
      {statusItems.map((item, index) => (
        <motion.div
          key={index}
          initial={{ opacity: 0, scale: 0.9 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ delay: index * 0.1 }}
          className="flex items-center gap-2 px-3 py-1.5 bg-dark-700/50 rounded-lg"
        >
          <item.icon className={`w-4 h-4 ${item.color}`} />
          <span className="text-xs text-gray-400">{item.label}:</span>
          <span className="text-xs font-medium text-white">{item.value}</span>
        </motion.div>
      ))}
    </div>
  );
};

export default AgentStatus;
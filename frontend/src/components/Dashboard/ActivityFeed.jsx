import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { FiClock, FiPlus, FiRefreshCw, FiTrash2 } from 'react-icons/fi';

const ActivityFeed = () => {
  const [activities, setActivities] = useState([]);

  useEffect(() => {
    // Sample activities - replace with real data
    const sampleActivities = [
      { id: 1, type: 'create', message: 'New memory added: "Project planning"', time: '2 min ago' },
      { id: 2, type: 'compress', message: '5 memories compressed', time: '15 min ago' },
      { id: 3, type: 'delete', message: '3 old memories forgotten', time: '1 hour ago' },
      { id: 4, type: 'create', message: 'New memory added: "Meeting notes"', time: '2 hours ago' },
      { id: 5, type: 'refresh', message: 'Knowledge graph updated', time: '3 hours ago' },
    ];
    setActivities(sampleActivities);
  }, []);

  const getIcon = (type) => {
    switch (type) {
      case 'create':
        return <FiPlus className="w-4 h-4 text-green-400" />;
      case 'compress':
        return <FiRefreshCw className="w-4 h-4 text-blue-400" />;
      case 'delete':
        return <FiTrash2 className="w-4 h-4 text-red-400" />;
      default:
        return <FiClock className="w-4 h-4 text-gray-400" />;
    }
  };

  return (
    <div className="bg-dark-800 rounded-xl border border-dark-700 p-6 h-full">
      <h3 className="text-lg font-semibold text-white mb-4">Recent Activity</h3>
      <div className="space-y-3">
        {activities.map((activity, index) => (
          <motion.div
            key={activity.id}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ delay: index * 0.1 }}
            className="flex items-start gap-3 p-3 rounded-lg hover:bg-dark-700/50 transition-colors"
          >
            <div className="p-1.5 rounded-lg bg-dark-700">{getIcon(activity.type)}</div>
            <div className="flex-1">
              <p className="text-sm text-gray-300">{activity.message}</p>
              <p className="text-xs text-gray-500 mt-0.5">{activity.time}</p>
            </div>
          </motion.div>
        ))}
      </div>
    </div>
  );
};

export default ActivityFeed;
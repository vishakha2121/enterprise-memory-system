import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import MemoryCard from './MemoryCard';

const MemoryList = ({ memories, onEdit, onDelete }) => {
  const [sortBy, setSortBy] = useState('newest');

  const sortedMemories = [...memories].sort((a, b) => {
    if (sortBy === 'newest') {
      return new Date(b.created_at) - new Date(a.created_at);
    } else if (sortBy === 'oldest') {
      return new Date(a.created_at) - new Date(b.created_at);
    } else if (sortBy === 'importance') {
      const importanceOrder = { critical: 4, high: 3, medium: 2, low: 1 };
      return importanceOrder[b.importance] - importanceOrder[a.importance];
    }
    return 0;
  });

  if (memories.length === 0) {
    return (
      <div className="text-center py-12 bg-dark-800 rounded-xl border border-dark-700">
        <div className="text-6xl mb-4">🧠</div>
        <h3 className="text-xl font-semibold text-gray-300">No Memories Yet</h3>
        <p className="text-gray-500 mt-2">Create your first memory to get started!</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="flex justify-between items-center">
        <p className="text-sm text-gray-400">{memories.length} memories found</p>
        <select
          value={sortBy}
          onChange={(e) => setSortBy(e.target.value)}
          className="px-3 py-1.5 bg-dark-700 border border-dark-600 rounded-lg text-gray-300 text-sm focus:border-primary-500 focus:outline-none"
        >
          <option value="newest">Newest First</option>
          <option value="oldest">Oldest First</option>
          <option value="importance">By Importance</option>
        </select>
      </div>

      <AnimatePresence>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {sortedMemories.map((memory, index) => (
            <motion.div
              key={memory.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.95 }}
              transition={{ delay: index * 0.05 }}
            >
              <MemoryCard
                memory={memory}
                onEdit={onEdit}
                onDelete={onDelete}
              />
            </motion.div>
          ))}
        </div>
      </AnimatePresence>
    </div>
  );
};

export default MemoryList;
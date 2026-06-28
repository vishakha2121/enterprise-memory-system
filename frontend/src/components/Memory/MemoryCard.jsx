import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FiEdit2, FiTrash2, FiMoreVertical, FiClock, FiTag } from 'react-icons/fi';
import { formatDistanceToNow } from 'date-fns';

const MemoryCard = ({ memory, onEdit, onDelete }) => {
  const [showActions, setShowActions] = useState(false);

  const getImportanceColor = (importance) => {
    const colors = {
      critical: 'text-red-400 bg-red-500/20',
      high: 'text-orange-400 bg-orange-500/20',
      medium: 'text-yellow-400 bg-yellow-500/20',
      low: 'text-green-400 bg-green-500/20',
    };
    return colors[importance] || colors.medium;
  };

  const getImportanceEmoji = (importance) => {
    const emojis = {
      critical: '🔴',
      high: '🟠',
      medium: '🟡',
      low: '🟢',
    };
    return emojis[importance] || '🟡';
  };

  return (
    <div className="group bg-dark-800 rounded-xl border border-dark-700 hover:border-primary-500/50 transition-all duration-300 p-4">
      <div className="flex justify-between items-start">
        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-2 mb-2">
            <span className={`px-2 py-0.5 rounded-full text-xs font-medium ${getImportanceColor(memory.importance)}`}>
              {getImportanceEmoji(memory.importance)} {memory.importance}
            </span>
            <span className="px-2 py-0.5 rounded-full text-xs bg-dark-700 text-gray-400">
              {memory.category || 'general'}
            </span>
          </div>
          <p className="text-gray-200 line-clamp-3">{memory.content}</p>
          {memory.summary && (
            <p className="text-sm text-gray-400 mt-2 line-clamp-2">
              <span className="text-xs text-gray-500">Summary: </span>
              {memory.summary}
            </p>
          )}
          <div className="flex items-center gap-4 mt-3 text-xs text-gray-500">
            <span className="flex items-center gap-1">
              <FiClock className="w-3 h-3" />
              {formatDistanceToNow(new Date(memory.created_at), { addSuffix: true })}
            </span>
            {memory.metadata?.source && (
              <span className="flex items-center gap-1">
                <FiTag className="w-3 h-3" />
                {memory.metadata.source}
              </span>
            )}
          </div>
        </div>

        <div className="relative">
          <button
            onClick={() => setShowActions(!showActions)}
            className="p-1.5 rounded-lg hover:bg-dark-700 transition-colors opacity-0 group-hover:opacity-100"
          >
            <FiMoreVertical className="w-4 h-4 text-gray-400" />
          </button>

          {showActions && (
            <div className="absolute right-0 mt-1 w-36 bg-dark-700 rounded-lg border border-dark-600 shadow-xl overflow-hidden z-10">
              <button
                onClick={() => {
                  onEdit(memory);
                  setShowActions(false);
                }}
                className="flex items-center gap-2 w-full px-3 py-2 text-sm text-gray-300 hover:bg-dark-600 transition-colors"
              >
                <FiEdit2 className="w-4 h-4" />
                Edit
              </button>
              <button
                onClick={() => {
                  onDelete(memory.id);
                  setShowActions(false);
                }}
                className="flex items-center gap-2 w-full px-3 py-2 text-sm text-red-400 hover:bg-dark-600 transition-colors"
              >
                <FiTrash2 className="w-4 h-4" />
                Delete
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default MemoryCard;
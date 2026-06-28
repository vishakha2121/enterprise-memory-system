import React from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { FiX, FiTag, FiClock, FiLink } from 'react-icons/fi';
import { formatDistanceToNow } from 'date-fns';

const NodeDetails = ({ node }) => {
  if (!node) {
    return (
      <div className="bg-dark-800 rounded-xl border border-dark-700 p-6 h-full flex items-center justify-center">
        <div className="text-center">
          <div className="text-4xl mb-3">🔍</div>
          <p className="text-gray-400">Select a node to view details</p>
        </div>
      </div>
    );
  }

  return (
    <motion.div
      initial={{ opacity: 0, x: 20 }}
      animate={{ opacity: 1, x: 0 }}
      className="bg-dark-800 rounded-xl border border-dark-700 p-6"
    >
      <div className="flex justify-between items-start mb-4">
        <div>
          <h4 className="text-lg font-semibold text-white">{node.label || 'Node'}</h4>
          <span className="inline-block px-2 py-0.5 mt-1 text-xs bg-primary-500/20 text-primary-400 rounded-full">
            {node.type || 'entity'}
          </span>
        </div>
      </div>

      <div className="space-y-3">
        {node.properties && (
          <div>
            <h5 className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-2">
              Properties
            </h5>
            <div className="space-y-1">
              {Object.entries(node.properties).map(([key, value]) => (
                <div key={key} className="flex justify-between text-sm">
                  <span className="text-gray-400">{key}:</span>
                  <span className="text-gray-200">{String(value)}</span>
                </div>
              ))}
            </div>
          </div>
        )}

        {node.created_at && (
          <div className="flex items-center gap-2 text-xs text-gray-500">
            <FiClock className="w-3 h-3" />
            <span>Created {formatDistanceToNow(new Date(node.created_at), { addSuffix: true })}</span>
          </div>
        )}

        {node.relations && node.relations.length > 0 && (
          <div>
            <h5 className="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-2">
              <FiLink className="inline w-3 h-3 mr-1" />
              Relations
            </h5>
            <div className="space-y-1">
              {node.relations.map((rel, index) => (
                <div key={index} className="text-sm text-gray-300">
                  {rel}
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </motion.div>
  );
};

export default NodeDetails;
import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { FiCompress, FiRefreshCw, FiAlertCircle } from 'react-icons/fi';
import { useCompression } from '../../hooks/useCompression';
import LoadingSpinner from '../Common/LoadingSpinner';
import Modal from '../Common/Modal';

const CompressionManager = () => {
  const { 
    stats, 
    loading, 
    compressionHistory,
    runCompression,
    fetchStats 
  } = useCompression();
  const [showConfirm, setShowConfirm] = useState(false);
  const [isCompressing, setIsCompressing] = useState(false);

  useEffect(() => {
    fetchStats();
  }, []);

  const handleCompress = async () => {
    setIsCompressing(true);
    await runCompression();
    setIsCompressing(false);
    setShowConfirm(false);
    await fetchStats();
  };

  if (loading) {
    return <LoadingSpinner />;
  }

  return (
    <div className="space-y-6">
      {/* Stats Overview */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-dark-800 p-4 rounded-xl border border-dark-700">
          <p className="text-sm text-gray-400">Total Memories</p>
          <p className="text-2xl font-bold text-white">{stats?.totalMemories || 0}</p>
        </div>
        <div className="bg-dark-800 p-4 rounded-xl border border-dark-700">
          <p className="text-sm text-gray-400">Compressed</p>
          <p className="text-2xl font-bold text-green-400">{stats?.compressedCount || 0}</p>
        </div>
        <div className="bg-dark-800 p-4 rounded-xl border border-dark-700">
          <p className="text-sm text-gray-400">Compression Ratio</p>
          <p className="text-2xl font-bold text-blue-400">{stats?.compressionRatio || 0}%</p>
        </div>
        <div className="bg-dark-800 p-4 rounded-xl border border-dark-700">
          <p className="text-sm text-gray-400">Space Saved</p>
          <p className="text-2xl font-bold text-purple-400">{stats?.spaceSaved || 0} MB</p>
        </div>
      </div>

      {/* Action Buttons */}
      <div className="flex gap-4">
        <button
          onClick={() => setShowConfirm(true)}
          disabled={isCompressing}
          className="px-6 py-3 bg-primary-500 hover:bg-primary-600 disabled:opacity-50 rounded-lg text-white font-medium transition-colors flex items-center gap-2"
        >
          {isCompressing ? (
            <>
              <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
              Compressing...
            </>
          ) : (
            <>
              <FiCompress className="w-4 h-4" />
              Run Compression
            </>
          )}
        </button>
        <button
          onClick={fetchStats}
          className="px-6 py-3 bg-dark-700 hover:bg-dark-600 rounded-lg text-gray-300 font-medium transition-colors flex items-center gap-2"
        >
          <FiRefreshCw className="w-4 h-4" />
          Refresh Stats
        </button>
      </div>

      {/* Compression History */}
      {compressionHistory && compressionHistory.length > 0 && (
        <div className="bg-dark-800 rounded-xl border border-dark-700 p-4">
          <h4 className="text-sm font-semibold text-gray-400 mb-3">Recent Compressions</h4>
          <div className="space-y-2">
            {compressionHistory.slice(0, 5).map((item, index) => (
              <div key={index} className="flex justify-between items-center p-2 bg-dark-700/50 rounded-lg">
                <div>
                  <p className="text-sm text-gray-300">
                    Compressed {item.count} memories
                  </p>
                  <p className="text-xs text-gray-500">
                    {new Date(item.timestamp).toLocaleString()}
                  </p>
                </div>
                <span className="text-xs text-green-400">
                  {item.ratio}% reduction
                </span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Confirm Modal */}
      <Modal
        isOpen={showConfirm}
        onClose={() => setShowConfirm(false)}
        title="Run Compression?"
      >
        <div className="space-y-4">
          <div className="flex items-start gap-3 p-3 bg-yellow-500/10 border border-yellow-500/20 rounded-lg">
            <FiAlertCircle className="w-5 h-5 text-yellow-500 flex-shrink-0 mt-0.5" />
            <div>
              <p className="text-sm text-gray-300">
                This will compress all eligible memories. This process may take a few moments.
              </p>
              <p className="text-xs text-gray-500 mt-1">
                {stats?.totalMemories || 0} memories will be analyzed for compression.
              </p>
            </div>
          </div>
          <div className="flex justify-end gap-2">
            <button
              onClick={() => setShowConfirm(false)}
              className="px-4 py-2 text-gray-400 hover:text-white transition-colors"
            >
              Cancel
            </button>
            <button
              onClick={handleCompress}
              className="px-4 py-2 bg-primary-500 hover:bg-primary-600 rounded-lg text-white font-medium transition-colors"
            >
              Confirm Compression
            </button>
          </div>
        </div>
      </Modal>
    </div>
  );
};

export default CompressionManager;
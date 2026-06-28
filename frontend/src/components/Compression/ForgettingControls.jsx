import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { 
  FiTrash2, 
  FiClock, 
  FiAlertCircle,
  FiSettings,
  FiInfo
} from 'react-icons/fi';
import { useCompression } from '../../hooks/useCompression';
import Modal from '../Common/Modal';

const ForgettingControls = () => {
  const { runForgetting, stats, loading } = useCompression();
  const [showModal, setShowModal] = useState(false);
  const [threshold, setThreshold] = useState(30);
  const [isRunning, setIsRunning] = useState(false);

  const handleForget = async () => {
    setIsRunning(true);
    await runForgetting(threshold);
    setIsRunning(false);
    setShowModal(false);
  };

  return (
    <div className="bg-dark-800 rounded-xl border border-dark-700 p-6">
      <div className="flex items-start justify-between">
        <div>
          <h3 className="text-lg font-semibold text-white flex items-center gap-2">
            <FiTrash2 className="w-5 h-5 text-red-400" />
            Forgetting Control
          </h3>
          <p className="text-sm text-gray-400 mt-1">
            Automatically forget old or low-importance memories
          </p>
        </div>
        <button
          onClick={() => setShowModal(true)}
          disabled={isRunning}
          className="px-4 py-2 bg-red-500/20 hover:bg-red-500/30 disabled:opacity-50 rounded-lg text-red-400 font-medium transition-colors flex items-center gap-2"
        >
          {isRunning ? (
            <>
              <div className="w-4 h-4 border-2 border-red-400 border-t-transparent rounded-full animate-spin" />
              Processing...
            </>
          ) : (
            <>
              <FiTrash2 className="w-4 h-4" />
              Run Forgetting
            </>
          )}
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-4">
        <div className="p-3 bg-dark-700/50 rounded-lg">
          <p className="text-xs text-gray-500">Memories to Forget</p>
          <p className="text-xl font-bold text-red-400">{stats?.forgettingCandidates || 0}</p>
        </div>
        <div className="p-3 bg-dark-700/50 rounded-lg">
          <p className="text-xs text-gray-500">Default Threshold</p>
          <p className="text-xl font-bold text-white">{threshold} days</p>
        </div>
        <div className="p-3 bg-dark-700/50 rounded-lg">
          <p className="text-xs text-gray-500">Last Run</p>
          <p className="text-sm font-semibold text-gray-300">
            {stats?.lastForgettingRun ? new Date(stats.lastForgettingRun).toLocaleDateString() : 'Never'}
          </p>
        </div>
      </div>

      {/* Info Box */}
      <div className="mt-4 p-3 bg-blue-500/10 border border-blue-500/20 rounded-lg flex items-start gap-2">
        <FiInfo className="w-5 h-5 text-blue-400 flex-shrink-0 mt-0.5" />
        <p className="text-xs text-gray-400">
          Memories older than {threshold} days with low importance will be forgotten.
          Critical memories are never automatically forgotten.
        </p>
      </div>

      {/* Modal */}
      <Modal
        isOpen={showModal}
        onClose={() => setShowModal(false)}
        title="Run Forgetting Process"
      >
        <div className="space-y-4">
          <div className="flex items-start gap-3 p-3 bg-yellow-500/10 border border-yellow-500/20 rounded-lg">
            <FiAlertCircle className="w-5 h-5 text-yellow-500 flex-shrink-0 mt-0.5" />
            <div>
              <p className="text-sm text-gray-300">
                This will permanently delete old memories based on the threshold.
              </p>
              <p className="text-xs text-gray-500 mt-1">
                {stats?.forgettingCandidates || 0} memories are eligible for forgetting.
              </p>
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">
              Forgetting Threshold (days)
            </label>
            <input
              type="range"
              min="7"
              max="90"
              value={threshold}
              onChange={(e) => setThreshold(parseInt(e.target.value))}
              className="w-full accent-primary-500"
            />
            <div className="flex justify-between text-xs text-gray-500">
              <span>7 days</span>
              <span className="text-primary-400 font-semibold">{threshold} days</span>
              <span>90 days</span>
            </div>
          </div>

          <div className="flex justify-end gap-2 pt-4 border-t border-dark-700">
            <button
              onClick={() => setShowModal(false)}
              className="px-4 py-2 text-gray-400 hover:text-white transition-colors"
            >
              Cancel
            </button>
            <button
              onClick={handleForget}
              disabled={isRunning}
              className="px-4 py-2 bg-red-500 hover:bg-red-600 disabled:opacity-50 rounded-lg text-white font-medium transition-colors"
            >
              {isRunning ? 'Processing...' : 'Confirm Forgetting'}
            </button>
          </div>
        </div>
      </Modal>
    </div>
  );
};

export default ForgettingControls;
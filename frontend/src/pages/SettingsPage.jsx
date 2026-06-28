import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FiSave, FiRefreshCw, FiTrash2 } from 'react-icons/fi';
import { useTheme } from '../context/ThemeContext';
import { useApp } from '../context/AppContext';

const SettingsPage = () => {
  const { theme, toggleTheme } = useTheme();
  const { settings, updateSettings } = useApp();
  const [localSettings, setLocalSettings] = useState(settings);

  const handleSave = () => {
    updateSettings(localSettings);
  };

  const handleReset = () => {
    if (window.confirm('Are you sure you want to reset all settings?')) {
      setLocalSettings({});
      updateSettings({});
    }
  };

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex justify-between items-center"
      >
        <div>
          <h1 className="text-3xl font-bold text-white">Settings</h1>
          <p className="text-gray-400 mt-1">Configure your AI Memory OS preferences.</p>
        </div>
        <div className="flex gap-2">
          <button
            onClick={handleSave}
            className="px-4 py-2 bg-primary-500 hover:bg-primary-600 rounded-lg text-white font-medium transition-colors flex items-center gap-2"
          >
            <FiSave className="w-4 h-4" />
            Save Changes
          </button>
          <button
            onClick={handleReset}
            className="px-4 py-2 bg-red-500/20 hover:bg-red-500/30 rounded-lg text-red-400 font-medium transition-colors flex items-center gap-2"
          >
            <FiRefreshCw className="w-4 h-4" />
            Reset
          </button>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Theme Settings */}
        <div className="bg-dark-800 rounded-xl border border-dark-700 p-6">
          <h3 className="text-lg font-semibold text-white mb-4">Appearance</h3>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <span className="text-gray-300">Dark Mode</span>
              <button
                onClick={toggleTheme}
                className={`w-12 h-6 rounded-full transition-colors ${
                  theme === 'dark' ? 'bg-primary-500' : 'bg-dark-600'
                }`}
              >
                <div
                  className={`w-5 h-5 bg-white rounded-full transition-transform ${
                    theme === 'dark' ? 'translate-x-6' : 'translate-x-0.5'
                  }`}
                />
              </button>
            </div>
          </div>
        </div>

        {/* Memory Settings */}
        <div className="bg-dark-800 rounded-xl border border-dark-700 p-6">
          <h3 className="text-lg font-semibold text-white mb-4">Memory Settings</h3>
          <div className="space-y-4">
            <div>
              <label className="text-sm text-gray-400 block mb-2">Compression Threshold</label>
              <input
                type="number"
                value={localSettings?.compressionThreshold || 10}
                onChange={(e) => setLocalSettings({ ...localSettings, compressionThreshold: parseInt(e.target.value) })}
                className="w-full px-3 py-2 bg-dark-700 border border-dark-600 rounded-lg text-white focus:border-primary-500 focus:outline-none"
              />
            </div>
            <div>
              <label className="text-sm text-gray-400 block mb-2">Forgetting Days</label>
              <input
                type="number"
                value={localSettings?.forgettingDays || 30}
                onChange={(e) => setLocalSettings({ ...localSettings, forgettingDays: parseInt(e.target.value) })}
                className="w-full px-3 py-2 bg-dark-700 border border-dark-600 rounded-lg text-white focus:border-primary-500 focus:outline-none"
              />
            </div>
          </div>
        </div>
      </div>

      {/* Danger Zone */}
      <div className="bg-red-500/10 border border-red-500/20 rounded-xl p-6">
        <h3 className="text-lg font-semibold text-red-400 mb-2">Danger Zone</h3>
        <p className="text-sm text-gray-400 mb-4">These actions are irreversible. Proceed with caution.</p>
        <button
          onClick={() => {
            if (window.confirm('Are you sure you want to delete all memories?')) {
              // Implement delete all
            }
          }}
          className="px-4 py-2 bg-red-500/20 hover:bg-red-500/30 rounded-lg text-red-400 font-medium transition-colors flex items-center gap-2"
        >
          <FiTrash2 className="w-4 h-4" />
          Delete All Memories
        </button>
      </div>
    </div>
  );
};

export default SettingsPage;
import React from 'react';
import { motion } from 'framer-motion';
import CompressionManager from '../components/Compression/CompressionManager';
import CompressionStats from '../components/Compression/CompressionStats';
import ForgettingControls from '../components/Compression/ForgettingControls';

const CompressionPage = () => {
  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex justify-between items-center"
      >
        <div>
          <h1 className="text-3xl font-bold text-white">Memory Compression</h1>
          <p className="text-gray-400 mt-1">Compress, deduplicate, and manage memory retention.</p>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <CompressionManager />
        </div>
        <div className="lg:col-span-1">
          <CompressionStats />
        </div>
      </div>

      <ForgettingControls />
    </div>
  );
};

export default CompressionPage;
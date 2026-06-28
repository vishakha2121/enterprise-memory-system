import React, { useState } from 'react';
import { motion } from 'framer-motion';
import MemoryManager from '../components/Memory/MemoryManager';

const MemoryPage = () => {
  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex justify-between items-center"
      >
        <div>
          <h1 className="text-3xl font-bold text-white">Memory Management</h1>
          <p className="text-gray-400 mt-1">Store, retrieve, and manage your AI memories.</p>
        </div>
      </motion.div>

      <MemoryManager />
    </div>
  );
};

export default MemoryPage;
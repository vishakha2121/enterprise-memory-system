import React, { useState } from 'react';
import { motion } from 'framer-motion';
import AgentInterface from '../components/Agent/AgentInterface';
import AgentStatus from '../components/Agent/AgentStatus';

const AgentPage = () => {
  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex justify-between items-center"
      >
        <div>
          <h1 className="text-3xl font-bold text-white">AI Agent</h1>
          <p className="text-gray-400 mt-1">Interact with the AI agent powered by memory.</p>
        </div>
        <AgentStatus />
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        <div className="lg:col-span-3">
          <AgentInterface />
        </div>
      </div>
    </div>
  );
};

export default AgentPage;
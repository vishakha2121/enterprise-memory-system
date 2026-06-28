import React, { useState } from 'react';
import { motion } from 'framer-motion';
import KnowledgeGraphViewer from '../components/KnowledgeGraph/KnowledgeGraphViewer';
import NodeDetails from '../components/KnowledgeGraph/NodeDetails';
import GraphControls from '../components/KnowledgeGraph/GraphControls';

const KnowledgePage = () => {
  const [selectedNode, setSelectedNode] = useState(null);

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="flex justify-between items-center"
      >
        <div>
          <h1 className="text-3xl font-bold text-white">Knowledge Graph</h1>
          <p className="text-gray-400 mt-1">Visualize and explore memory relationships.</p>
        </div>
        <GraphControls />
      </motion.div>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        <div className="lg:col-span-3">
          <KnowledgeGraphViewer onNodeSelect={setSelectedNode} />
        </div>
        <div className="lg:col-span-1">
          <NodeDetails node={selectedNode} />
        </div>
      </div>
    </div>
  );
};

export default KnowledgePage;
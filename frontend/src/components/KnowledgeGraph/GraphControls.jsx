import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FiFilter, FiLayers, FiRefreshCw, FiSearch } from 'react-icons/fi';
import { useKnowledge } from '../../hooks/useKnowledge';

const GraphControls = () => {
  const { fetchGraph, searchGraph } = useKnowledge();
  const [searchQuery, setSearchQuery] = useState('');
  const [filterType, setFilterType] = useState('all');

  const handleSearch = (e) => {
    e.preventDefault();
    if (searchQuery.trim()) {
      searchGraph(searchQuery);
    }
  };

  return (
    <div className="flex flex-wrap gap-2">
      <form onSubmit={handleSearch} className="flex">
        <div className="relative">
          <FiSearch className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-500 w-4 h-4" />
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search graph..."
            className="pl-9 pr-3 py-2 bg-dark-700 border border-dark-600 rounded-l-lg text-gray-200 placeholder-gray-500 focus:border-primary-500 focus:outline-none text-sm w-48"
          />
        </div>
        <button
          type="submit"
          className="px-3 py-2 bg-primary-500 hover:bg-primary-600 rounded-r-lg text-white text-sm transition-colors"
        >
          Search
        </button>
      </form>

      <select
        value={filterType}
        onChange={(e) => setFilterType(e.target.value)}
        className="px-3 py-2 bg-dark-700 border border-dark-600 rounded-lg text-gray-300 text-sm focus:border-primary-500 focus:outline-none"
      >
        <option value="all">All Nodes</option>
        <option value="memory">Memories</option>
        <option value="entity">Entities</option>
        <option value="concept">Concepts</option>
        <option value="event">Events</option>
      </select>

      <button
        onClick={() => fetchGraph()}
        className="px-3 py-2 bg-dark-700 hover:bg-dark-600 rounded-lg text-gray-400 transition-colors"
      >
        <FiRefreshCw className="w-4 h-4" />
      </button>
    </div>
  );
};

export default GraphControls;
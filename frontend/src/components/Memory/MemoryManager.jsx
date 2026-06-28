import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { FiPlus, FiSearch, FiFilter, FiRefreshCw } from 'react-icons/fi';
import MemoryList from './MemoryList';
import MemoryForm from './MemoryForm';
import MemorySearch from './MemorySearch';
import { useMemory } from '../../hooks/useMemory';
import LoadingSpinner from '../Common/LoadingSpinner';
import Modal from '../Common/Modal';

const MemoryManager = () => {
  const { memories, loading, fetchMemories, createMemory, deleteMemory, updateMemory } = useMemory();
  const [showForm, setShowForm] = useState(false);
  const [editingMemory, setEditingMemory] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchMemories();
  }, []);

  const handleCreate = async (data) => {
    await createMemory(data);
    setShowForm(false);
  };

  const handleUpdate = async (data) => {
    await updateMemory(editingMemory.id, data);
    setEditingMemory(null);
    setShowForm(false);
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this memory?')) {
      await deleteMemory(id);
    }
  };

  const handleEdit = (memory) => {
    setEditingMemory(memory);
    setShowForm(true);
  };

  const filteredMemories = memories.filter(memory => {
    const matchesSearch = memory.content.toLowerCase().includes(searchQuery.toLowerCase());
    const matchesFilter = filter === 'all' || memory.importance === filter || memory.category === filter;
    return matchesSearch && matchesFilter;
  });

  if (loading && memories.length === 0) {
    return <LoadingSpinner />;
  }

  return (
    <div className="space-y-6">
      {/* Header Actions */}
      <div className="flex flex-wrap gap-4 items-center justify-between">
        <div className="flex-1 min-w-[200px]">
          <MemorySearch value={searchQuery} onChange={setSearchQuery} />
        </div>
        <div className="flex gap-2">
          <select
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
            className="px-3 py-2 bg-dark-700 border border-dark-600 rounded-lg text-gray-300 text-sm focus:border-primary-500 focus:outline-none"
          >
            <option value="all">All Categories</option>
            <option value="general">General</option>
            <option value="work">Work</option>
            <option value="personal">Personal</option>
            <option value="high">High Importance</option>
            <option value="medium">Medium Importance</option>
            <option value="low">Low Importance</option>
          </select>
          <button
            onClick={() => fetchMemories()}
            className="p-2 bg-dark-700 hover:bg-dark-600 rounded-lg transition-colors"
          >
            <FiRefreshCw className="w-5 h-5 text-gray-400" />
          </button>
          <button
            onClick={() => {
              setEditingMemory(null);
              setShowForm(true);
            }}
            className="px-4 py-2 bg-primary-500 hover:bg-primary-600 rounded-lg text-white font-medium transition-colors flex items-center gap-2"
          >
            <FiPlus className="w-4 h-4" />
            New Memory
          </button>
        </div>
      </div>

      {/* Memory List */}
      <MemoryList
        memories={filteredMemories}
        onEdit={handleEdit}
        onDelete={handleDelete}
      />

      {/* Create/Edit Modal */}
      <Modal
        isOpen={showForm}
        onClose={() => {
          setShowForm(false);
          setEditingMemory(null);
        }}
        title={editingMemory ? 'Edit Memory' : 'Create New Memory'}
      >
        <MemoryForm
          initialData={editingMemory}
          onSubmit={editingMemory ? handleUpdate : handleCreate}
          onCancel={() => {
            setShowForm(false);
            setEditingMemory(null);
          }}
        />
      </Modal>
    </div>
  );
};

export default MemoryManager;
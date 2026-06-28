import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { FiSave, FiX, FiInfo } from 'react-icons/fi';

const MemoryForm = ({ initialData, onSubmit, onCancel }) => {
  const [formData, setFormData] = useState({
    content: '',
    importance: 'medium',
    category: 'general',
    metadata: {},
  });
  const [errors, setErrors] = useState({});

  useEffect(() => {
    if (initialData) {
      setFormData({
        content: initialData.content || '',
        importance: initialData.importance || 'medium',
        category: initialData.category || 'general',
        metadata: initialData.metadata || {},
      });
    }
  }, [initialData]);

  const validate = () => {
    const newErrors = {};
    if (!formData.content.trim() || formData.content.length < 3) {
      newErrors.content = 'Content must be at least 3 characters';
    }
    if (formData.content.length > 10000) {
      newErrors.content = 'Content must be less than 10000 characters';
    }
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (validate()) {
      onSubmit(formData);
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">
          Content <span className="text-red-400">*</span>
        </label>
        <textarea
          name="content"
          value={formData.content}
          onChange={handleChange}
          placeholder="What do you want to remember?"
          rows={6}
          className={`w-full px-3 py-2 bg-dark-700 border ${
            errors.content ? 'border-red-500' : 'border-dark-600'
          } rounded-lg text-gray-200 placeholder-gray-500 focus:border-primary-500 focus:outline-none transition-colors resize-none`}
        />
        {errors.content && (
          <p className="text-xs text-red-400 mt-1">{errors.content}</p>
        )}
        <p className="text-xs text-gray-500 mt-1">
          {formData.content.length}/10000 characters
        </p>
      </div>

      <div className="grid grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-1">
            Importance
          </label>
          <select
            name="importance"
            value={formData.importance}
            onChange={handleChange}
            className="w-full px-3 py-2 bg-dark-700 border border-dark-600 rounded-lg text-gray-300 focus:border-primary-500 focus:outline-none"
          >
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
            <option value="critical">Critical</option>
          </select>
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-300 mb-1">
            Category
          </label>
          <select
            name="category"
            value={formData.category}
            onChange={handleChange}
            className="w-full px-3 py-2 bg-dark-700 border border-dark-600 rounded-lg text-gray-300 focus:border-primary-500 focus:outline-none"
          >
            <option value="general">General</option>
            <option value="work">Work</option>
            <option value="personal">Personal</option>
            <option value="learning">Learning</option>
            <option value="project">Project</option>
            <option value="meeting">Meeting</option>
            <option value="idea">Idea</option>
          </select>
        </div>
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-300 mb-1">
          Tags (comma separated)
        </label>
        <input
          name="tags"
          value={formData.metadata?.tags?.join(', ') || ''}
          onChange={(e) => {
            const tags = e.target.value.split(',').map(t => t.trim()).filter(Boolean);
            setFormData(prev => ({
              ...prev,
              metadata: { ...prev.metadata, tags }
            }));
          }}
          placeholder="e.g., important, project, meeting"
          className="w-full px-3 py-2 bg-dark-700 border border-dark-600 rounded-lg text-gray-200 placeholder-gray-500 focus:border-primary-500 focus:outline-none"
        />
      </div>

      <div className="flex items-start gap-2 p-3 bg-primary-500/10 border border-primary-500/20 rounded-lg">
        <FiInfo className="w-5 h-5 text-primary-400 flex-shrink-0 mt-0.5" />
        <p className="text-xs text-gray-400">
          Memories with higher importance are kept longer. Critical memories are never forgotten automatically.
        </p>
      </div>

      <div className="flex justify-end gap-2 pt-4 border-t border-dark-700">
        <button
          type="button"
          onClick={onCancel}
          className="px-4 py-2 text-gray-400 hover:text-white transition-colors"
        >
          Cancel
        </button>
        <button
          type="submit"
          className="px-4 py-2 bg-primary-500 hover:bg-primary-600 rounded-lg text-white font-medium transition-colors flex items-center gap-2"
        >
          <FiSave className="w-4 h-4" />
          {initialData ? 'Update Memory' : 'Save Memory'}
        </button>
      </div>
    </form>
  );
};

export default MemoryForm;
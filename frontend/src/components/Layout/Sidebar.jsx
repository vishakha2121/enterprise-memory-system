import React from 'react';
import { NavLink } from 'react-router-dom';
import { motion } from 'framer-motion';
import {
  FiHome,
  FiDatabase,
  FiShare2,
  FiCompress,
  FiCpu,
  FiSettings,
  FiChevronLeft,
  FiBarChart2,
  FiLayers,
  FiActivity,
} from 'react-icons/fi';
import { useApp } from '../../context/AppContext';

const Sidebar = ({ onClose }) => {
  const { stats } = useApp();

  const menuItems = [
    { path: '/dashboard', icon: FiHome, label: 'Dashboard' },
    { path: '/memories', icon: FiDatabase, label: 'Memories', badge: stats?.totalMemories },
    { path: '/knowledge', icon: FiShare2, label: 'Knowledge Graph' },
    { path: '/compression', icon: FiCompress, label: 'Compression' },
    { path: '/agent', icon: FiCpu, label: 'AI Agent' },
    { path: '/settings', icon: FiSettings, label: 'Settings' },
  ];

  return (
    <aside className="h-full bg-dark-800 border-r border-dark-700 flex flex-col">
      {/* Logo */}
      <div className="flex items-center justify-between p-4 border-b border-dark-700">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-gradient-to-r from-primary-500 to-purple-500 flex items-center justify-center">
            <FiActivity className="w-5 h-5 text-white" />
          </div>
          <div>
            <h1 className="text-lg font-bold bg-gradient-to-r from-primary-400 to-purple-400 bg-clip-text text-transparent">
              AI Memory OS
            </h1>
            <p className="text-xs text-gray-500">v1.0.0</p>
          </div>
        </div>
        <button
          onClick={onClose}
          className="lg:hidden p-1 rounded-lg hover:bg-dark-700 transition-colors"
        >
          <FiChevronLeft className="w-5 h-5 text-gray-400" />
        </button>
      </div>

      {/* Navigation */}
      <nav className="flex-1 overflow-y-auto p-3 space-y-1">
        {menuItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) =>
              `flex items-center justify-between px-3 py-2.5 rounded-lg transition-all duration-200 ${
                isActive
                  ? 'bg-primary-500/20 text-primary-400 border border-primary-500/20'
                  : 'text-gray-400 hover:bg-dark-700 hover:text-gray-200'
              }`
            }
          >
            <div className="flex items-center gap-3">
              <item.icon className="w-5 h-5" />
              <span className="text-sm font-medium">{item.label}</span>
            </div>
            {item.badge && (
              <span className="px-2 py-0.5 text-xs font-semibold bg-primary-500/20 text-primary-400 rounded-full">
                {item.badge}
              </span>
            )}
          </NavLink>
        ))}
      </nav>

      {/* Footer Stats */}
      <div className="p-4 border-t border-dark-700">
        <div className="grid grid-cols-2 gap-2">
          <div className="p-2 bg-dark-700/50 rounded-lg">
            <p className="text-xs text-gray-500">Memories</p>
            <p className="text-sm font-semibold text-white">{stats?.totalMemories || 0}</p>
          </div>
          <div className="p-2 bg-dark-700/50 rounded-lg">
            <p className="text-xs text-gray-500">Compressed</p>
            <p className="text-sm font-semibold text-white">{stats?.compressedMemories || 0}</p>
          </div>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
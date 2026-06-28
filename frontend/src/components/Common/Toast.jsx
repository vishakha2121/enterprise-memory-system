import React, { useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  FiCheckCircle, 
  FiAlertCircle, 
  FiAlertTriangle, 
  FiInfo,
  FiX 
} from 'react-icons/fi';

const Toast = ({ message, type = 'info', duration = 3000, onClose }) => {
  useEffect(() => {
    if (duration > 0) {
      const timer = setTimeout(() => {
        onClose();
      }, duration);
      return () => clearTimeout(timer);
    }
  }, [duration, onClose]);

  const configs = {
    success: {
      icon: FiCheckCircle,
      bg: 'bg-green-500/20',
      border: 'border-green-500/30',
      iconColor: 'text-green-400',
    },
    error: {
      icon: FiAlertCircle,
      bg: 'bg-red-500/20',
      border: 'border-red-500/30',
      iconColor: 'text-red-400',
    },
    warning: {
      icon: FiAlertTriangle,
      bg: 'bg-yellow-500/20',
      border: 'border-yellow-500/30',
      iconColor: 'text-yellow-400',
    },
    info: {
      icon: FiInfo,
      bg: 'bg-blue-500/20',
      border: 'border-blue-500/30',
      iconColor: 'text-blue-400',
    },
  };

  const config = configs[type] || configs.info;
  const Icon = config.icon;

  return (
    <motion.div
      initial={{ opacity: 0, y: -20, scale: 0.95 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      exit={{ opacity: 0, y: -20, scale: 0.95 }}
      className={`flex items-center gap-3 p-4 rounded-xl border ${config.bg} ${config.border} shadow-xl`}
    >
      <Icon className={`w-5 h-5 ${config.iconColor} flex-shrink-0`} />
      <p className="text-sm text-gray-200 flex-1">{message}</p>
      <button
        onClick={onClose}
        className="p-1 hover:bg-white/10 rounded-lg transition-colors"
      >
        <FiX className="w-4 h-4 text-gray-400" />
      </button>
    </motion.div>
  );
};

export default Toast;
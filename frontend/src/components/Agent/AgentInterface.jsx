import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { FiSend, FiRefreshCw, FiSettings, FiInfo } from 'react-icons/fi';
import { useAgent } from '../../hooks/useAgent';
import ChatWindow from './ChatWindow';
import AgentStatus from './AgentStatus';
import LoadingSpinner from '../Common/LoadingSpinner';

const AgentInterface = () => {
  const [message, setMessage] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const { messages, sendMessage, clearMessages, isConnected, sessionId } = useAgent();
  const inputRef = useRef(null);

  useEffect(() => {
    if (inputRef.current) {
      inputRef.current.focus();
    }
  }, []);

  const handleSend = async () => {
    if (!message.trim()) return;

    const userMessage = message;
    setMessage('');
    setIsTyping(true);

    try {
      await sendMessage(userMessage);
    } finally {
      setIsTyping(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="bg-dark-800 rounded-xl border border-dark-700 overflow-hidden">
      {/* Header */}
      <div className="flex justify-between items-center p-4 border-b border-dark-700">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-full bg-gradient-to-r from-primary-500 to-purple-500 flex items-center justify-center">
            <span className="text-white text-lg font-bold">AI</span>
          </div>
          <div>
            <h4 className="text-sm font-semibold text-white">Memory Agent</h4>
            <div className="flex items-center gap-2">
              <span className={`w-2 h-2 rounded-full ${isConnected ? 'bg-green-500' : 'bg-red-500'}`} />
              <span className="text-xs text-gray-400">
                {isConnected ? 'Connected' : 'Disconnected'}
              </span>
              <span className="text-xs text-gray-500">•</span>
              <span className="text-xs text-gray-500">Session: {sessionId?.slice(0, 8) || 'N/A'}</span>
            </div>
          </div>
        </div>
        <div className="flex gap-2">
          <button
            onClick={clearMessages}
            className="p-2 rounded-lg hover:bg-dark-700 transition-colors"
            title="Clear Chat"
          >
            <FiRefreshCw className="w-4 h-4 text-gray-400" />
          </button>
          <button
            className="p-2 rounded-lg hover:bg-dark-700 transition-colors"
            title="Settings"
          >
            <FiSettings className="w-4 h-4 text-gray-400" />
          </button>
        </div>
      </div>

      {/* Chat Window */}
      <ChatWindow messages={messages} isTyping={isTyping} />

      {/* Input Area */}
      <div className="p-4 border-t border-dark-700">
        <div className="flex gap-2">
          <div className="flex-1 relative">
            <textarea
              ref={inputRef}
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Ask me anything..."
              rows={1}
              className="w-full px-4 py-3 bg-dark-700 border border-dark-600 rounded-lg text-gray-200 placeholder-gray-500 focus:border-primary-500 focus:outline-none resize-none"
              style={{ minHeight: '48px', maxHeight: '120px' }}
            />
          </div>
          <button
            onClick={handleSend}
            disabled={!message.trim() || !isConnected}
            className="px-6 py-3 bg-primary-500 hover:bg-primary-600 disabled:opacity-50 disabled:cursor-not-allowed rounded-lg text-white font-medium transition-colors flex items-center gap-2"
          >
            <FiSend className="w-4 h-4" />
            Send
          </button>
        </div>
        <div className="flex justify-between text-xs text-gray-500 mt-2">
          <span>Press Enter to send, Shift+Enter for new line</span>
          <span className="flex items-center gap-1">
            <FiInfo className="w-3 h-3" />
            {messages.length} messages
          </span>
        </div>
      </div>
    </div>
  );
};

export default AgentInterface;
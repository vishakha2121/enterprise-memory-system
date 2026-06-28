import { useState, useEffect, useCallback, useRef } from 'react';
import { agentService } from '../services/agentService';
import toast from 'react-hot-toast';

export const useAgent = () => {
  const [messages, setMessages] = useState([]);
  const [isConnected, setIsConnected] = useState(false);
  const [sessionId, setSessionId] = useState(null);
  const [isSending, setIsSending] = useState(false);
  const [stats, setStats] = useState({});
  const wsRef = useRef(null);

  // Initialize WebSocket connection
  useEffect(() => {
    const session = sessionId || `session_${Date.now()}`;
    setSessionId(session);

    const ws = agentService.createWebSocket(session);
    wsRef.current = ws;

    ws.onopen = () => {
      setIsConnected(true);
      console.log('WebSocket connected');
      // Send init message
      ws.send(JSON.stringify({ type: 'init', session_id: session }));
    };

    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        if (data.type === 'connected') {
          setSessionId(data.session_id);
        } else if (data.type === 'response') {
          setMessages(prev => [...prev, {
            role: 'assistant',
            content: data.content,
            timestamp: data.timestamp || new Date().toISOString(),
          }]);
          setIsSending(false);
        } else if (data.type === 'error') {
          toast.error(data.message || 'WebSocket error');
          setIsSending(false);
        }
      } catch (error) {
        console.error('WebSocket message error:', error);
      }
    };

    ws.onerror = (error) => {
      console.error('WebSocket error:', error);
      setIsConnected(false);
      toast.error('WebSocket connection error');
    };

    ws.onclose = () => {
      setIsConnected(false);
      console.log('WebSocket disconnected');
    };

    // Fetch stats
    fetchStatus();

    return () => {
      if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
        wsRef.current.close();
      }
    };
  }, []);

  // Send message via WebSocket
  const sendMessage = useCallback(async (content) => {
    if (!content.trim()) return;
    if (!wsRef.current || wsRef.current.readyState !== WebSocket.OPEN) {
      toast.error('WebSocket not connected');
      return;
    }

    setMessages(prev => [...prev, {
      role: 'user',
      content,
      timestamp: new Date().toISOString(),
    }]);

    setIsSending(true);

    try {
      wsRef.current.send(JSON.stringify({
        type: 'message',
        content,
        session_id: sessionId,
        context_memories: 5,
      }));
    } catch (error) {
      console.error('Failed to send message:', error);
      toast.error('Failed to send message');
      setIsSending(false);
    }
  }, [sessionId]);

  // Clear messages
  const clearMessages = useCallback(() => {
    setMessages([]);
    toast.success('Chat cleared');
  }, []);

  // Fetch agent status
  const fetchStatus = useCallback(async () => {
    try {
      const status = await agentService.getStatus();
      setStats(status);
    } catch (error) {
      console.error('Failed to fetch agent status:', error);
    }
  }, []);

  // Reset session
  const resetSession = useCallback(async () => {
    try {
      if (sessionId) {
        await agentService.resetSession(sessionId);
        setMessages([]);
        toast.success('Session reset successfully');
      }
    } catch (error) {
      toast.error('Failed to reset session');
      console.error(error);
    }
  }, [sessionId]);

  return {
    messages,
    sendMessage,
    clearMessages,
    isConnected,
    sessionId,
    isSending,
    stats,
    fetchStatus,
    resetSession,
  };
};
from typing import List, Dict, Any, Optional
from datetime import datetime
import logging
import asyncio
import json

from ..database.models import AgentMessage, AgentResponse, MemoryResponse
from ..services.memory_service import MemoryService
from ..services.vector_service import VectorService
from ..services.knowledge_service import KnowledgeService
from ..core.langgraph.graph_builder import AgentGraphBuilder
from ..utils.gemini_helper import GeminiHelper

logger = logging.getLogger(__name__)

class AgentService:
    """Service for agent operations"""
    
    def __init__(self):
        self.memory_service = MemoryService()
        self.vector_service = VectorService()
        self.knowledge_service = KnowledgeService()
        self.gemini_helper = GeminiHelper()
        self.graph_builder = AgentGraphBuilder()
        self.sessions = {}
    
    async def process_message(self, message: str, session_id: str = None, context_memories: int = 5) -> AgentResponse:
        """Process a message with the agent"""
        try:
            # Initialize session
            if session_id not in self.sessions:
                self.sessions[session_id] = {
                    'messages': [],
                    'context': [],
                    'started_at': datetime.now()
                }
            
            # Get relevant memories
            relevant_memories = await self._get_relevant_memories(message, context_memories)
            
            # Build context
            context = self._build_context(relevant_memories, session_id)
            
            # Add message to session
            self.sessions[session_id]['messages'].append({
                'role': 'user',
                'content': message,
                'timestamp': datetime.now()
            })
            
            # Process with LangGraph
            result = await self.graph_builder.process(
                message,
                context,
                relevant_memories
            )
            
            # Generate response with Gemini
            response_text = await self._generate_response(message, context, result)
            
            # Store the conversation as memory
            await self._store_conversation(message, response_text, session_id)
            
            # Create response
            agent_response = AgentResponse(
                message=response_text,
                context_used=[m.id for m in relevant_memories],
                confidence=result.get('confidence', 0.8),
                related_memories=[m.id for m in relevant_memories[:3]]
            )
            
            # Add assistant message to session
            self.sessions[session_id]['messages'].append({
                'role': 'assistant',
                'content': response_text,
                'timestamp': datetime.now()
            })
            
            return agent_response
            
        except Exception as e:
            logger.error(f"Error processing agent message: {e}")
            raise
    
    async def _get_relevant_memories(self, message: str, limit: int = 5) -> List[MemoryResponse]:
        """Get relevant memories for the message"""
        try:
            # Search semantically
            semantic_results = await self.vector_service.search_similar(message, limit)
            
            memories = []
            for result in semantic_results:
                memory_id = result.get('metadata', {}).get('memory_id')
                if memory_id:
                    memory = await self.memory_service.get_memory_by_id(memory_id)
                    if memory:
                        memories.append(memory)
            
            return memories
            
        except Exception as e:
            logger.error(f"Error getting relevant memories: {e}")
            return []
    
    def _build_context(self, memories: List[MemoryResponse], session_id: str) -> Dict[str, Any]:
        """Build context for the agent"""
        context = {
            'memories': [],
            'conversation_history': [],
            'session_info': {}
        }
        
        # Add memories
        for memory in memories:
            context['memories'].append({
                'content': memory.content,
                'summary': memory.summary,
                'importance': memory.importance,
                'timestamp': memory.timestamp.isoformat()
            })
        
        # Add conversation history
        if session_id in self.sessions:
            session = self.sessions[session_id]
            context['conversation_history'] = session['messages'][-10:]  # Last 10 messages
            context['session_info'] = {
                'started_at': session['started_at'].isoformat(),
                'message_count': len(session['messages'])
            }
        
        return context
    
    async def _generate_response(self, message: str, context: Dict[str, Any], result: Dict[str, Any]) -> str:
        """Generate response using Gemini"""
        try:
            # Build prompt
            prompt = f"""
            You are an AI assistant with long-term memory capabilities.
            
            Current Context:
            - Relevant memories: {json.dumps(context['memories'][:3], indent=2)}
            - Conversation history: {json.dumps(context['conversation_history'][-5:], indent=2)}
            
            Agent Analysis:
            - Intent: {result.get('intent', 'general')}
            - Entities: {result.get('entities', [])}
            - Confidence: {result.get('confidence', 0.8)}
            
            User Message: {message}
            
            Provide a helpful, contextual response using the memories and context above.
            If memories are relevant, reference them naturally in your response.
            """
            
            response = await self.gemini_helper.generate_content(prompt)
            return response
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return "I apologize, but I encountered an error processing your request."
    
    async def _store_conversation(self, user_message: str, assistant_response: str, session_id: str):
        """Store conversation as memory"""
        try:
            # Combine messages
            content = f"User: {user_message}\nAssistant: {assistant_response}"
            
            # Create memory
            from ..database.models import MemoryCreate
            
            memory = MemoryCreate(
                content=content,
                summary=f"Conversation about: {user_message[:100]}...",
                category="conversation",
                importance="medium",
                metadata={
                    "session_id": session_id,
                    "timestamp": datetime.now().isoformat(),
                    "type": "conversation"
                }
            )
            
            await self.memory_service.create_memory(memory)
            
        except Exception as e:
            logger.error(f"Error storing conversation: {e}")
    
    async def reset_session(self, session_id: str) -> bool:
        """Reset an agent session"""
        try:
            if session_id in self.sessions:
                # Archive session data
                self.sessions[session_id]['archived'] = True
                # Create new session
                self.sessions[session_id] = {
                    'messages': [],
                    'context': [],
                    'started_at': datetime.now(),
                    'previous_session': self.sessions[session_id]
                }
            return True
            
        except Exception as e:
            logger.error(f"Error resetting session: {e}")
            return False
    
    async def get_status(self) -> Dict[str, Any]:
        """Get agent status"""
        return {
            'status': 'active',
            'sessions': len(self.sessions),
            'memory_count': await self.memory_service.get_importance_stats() if self.memory_service else 0,
            'timestamp': datetime.now().isoformat()
        }
    
    async def get_active_sessions(self) -> List[Dict[str, Any]]:
        """Get active sessions"""
        sessions = []
        for session_id, session in self.sessions.items():
            if not session.get('archived', False):
                sessions.append({
                    'session_id': session_id,
                    'message_count': len(session['messages']),
                    'started_at': session['started_at'].isoformat(),
                    'last_message': session['messages'][-1] if session['messages'] else None
                })
        return sessions
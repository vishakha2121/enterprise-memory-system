import logging
from typing import Dict, Any
from .state import AgentState
from .nodes import AgentNodes

logger = logging.getLogger(__name__)

class AgentGraphBuilder:
    """Build and manage the LangGraph agent workflow"""
    
    def __init__(self):
        self.nodes = AgentNodes()
        self.active_sessions = {}
    
    async def process(self, message: str, context: Dict[str, Any], memories: list) -> Dict[str, Any]:
        """Process a message through the agent workflow"""
        try:
            # Initialize state
            state = AgentState()
            state.current_message = message
            state.context = context
            
            # Add memories to state
            for memory in memories:
                state.add_memory({
                    'id': memory.id,
                    'content': memory.content,
                    'summary': memory.summary,
                    'importance': memory.importance,
                    'timestamp': memory.timestamp.isoformat()
                })
            
            # Run workflow
            state = await self.nodes.analyze_intent(state)
            state = await self.nodes.retrieve_memories(state)
            state = await self.nodes.generate_response(state)
            
            # Prepare result
            result = {
                'response': state.response,
                'intent': state.intent,
                'entities': state.entities,
                'confidence': state.confidence,
                'memories_used': [m['id'] for m in state.relevant_memories],
                'is_complete': state.is_complete
            }
            
            return result
            
        except Exception as e:
            logger.error(f"Error processing message through graph: {e}")
            return {
                'response': "I apologize, but I encountered an error processing your request.",
                'error': str(e),
                'is_complete': True
            }
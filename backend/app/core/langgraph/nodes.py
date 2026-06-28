import logging
from typing import Dict, Any
from .state import AgentState
from ...utils.gemini_helper import GeminiHelper
from ...services.memory_service import MemoryService

logger = logging.getLogger(__name__)

class AgentNodes:
    """Nodes for the LangGraph agent workflow"""
    
    def __init__(self):
        self.gemini_helper = GeminiHelper()
        self.memory_service = MemoryService()
    
    async def analyze_intent(self, state: AgentState) -> AgentState:
        """Analyze the intent of the user message"""
        try:
            prompt = f"""
            Analyze the following message and determine:
            1. Intent (greeting, question, command, request, etc.)
            2. Entities mentioned (people, places, things)
            3. Sentiment (positive, negative, neutral)
            4. Confidence level (0-1)
            
            Message: {state.current_message}
            """
            
            response = await self.gemini_helper.generate_content(prompt)
            
            # Parse response (simplified)
            # In production, parse the response properly
            state.intent = "general"  # Default
            state.entities = []
            state.sentiment = "neutral"
            state.confidence = 0.7
            
            return state
            
        except Exception as e:
            logger.error(f"Error analyzing intent: {e}")
            state.set_error(f"Intent analysis failed: {str(e)}")
            return state
    
    async def retrieve_memories(self, state: AgentState) -> AgentState:
        """Retrieve relevant memories for the current message"""
        try:
            if not state.current_message:
                return state
            
            # Search for relevant memories
            memories = await self.memory_service.semantic_search(
                state.current_message,
                limit=5
            )
            
            for memory in memories:
                state.add_memory({
                    'id': memory.id,
                    'content': memory.content,
                    'summary': memory.summary,
                    'importance': memory.importance,
                    'timestamp': memory.timestamp.isoformat()
                })
            
            return state
            
        except Exception as e:
            logger.error(f"Error retrieving memories: {e}")
            state.set_error(f"Memory retrieval failed: {str(e)}")
            return state
    
    async def generate_response(self, state: AgentState) -> AgentState:
        """Generate a response based on the context"""
        try:
            # Build context for response
            context_text = f"Current message: {state.current_message}\n"
            
            if state.relevant_memories:
                context_text += "Relevant memories:\n"
                for memory in state.relevant_memories[:3]:
                    context_text += f"- {memory['content'][:200]}...\n"
            
            context_text += f"Intent: {state.intent}\n"
            context_text += f"Sentiment: {state.sentiment}\n"
            
            prompt = f"""
            Generate a helpful response based on the following context:
            
            {context_text}
            
            If there are relevant memories, reference them naturally in your response.
            Be conversational and helpful.
            """
            
            response = await self.gemini_helper.generate_content(prompt)
            
            state.response = response
            state.is_complete = True
            
            return state
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            state.set_error(f"Response generation failed: {str(e)}")
            state.response = "I apologize, but I encountered an error generating a response."
            state.is_complete = True
            return state
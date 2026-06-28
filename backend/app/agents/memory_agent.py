import logging
from typing import List, Dict, Any, Optional
from datetime import datetime

from ..services.memory_service import MemoryService
from ..services.vector_service import VectorService
from ..utils.gemini_helper import GeminiHelper

logger = logging.getLogger(__name__)

class MemoryAgent:
    """Agent for managing memory operations"""
    
    def __init__(self):
        self.memory_service = MemoryService()
        self.vector_service = VectorService()
        self.gemini_helper = GeminiHelper()
    
    async def analyze_and_categorize(self, content: str) -> Dict[str, Any]:
        """Analyze content and suggest categorization"""
        prompt = f"""
        Analyze the following content and suggest:
        1. Category (general, work, personal, learning, etc.)
        2. Importance (low, medium, high, critical)
        3. Key concepts/entities
        4. Suggested tags
        
        Content: {content}
        
        Return as JSON.
        """
        
        response = await self.gemini_helper.generate_content(prompt)
        
        try:
            import json
            return json.loads(response)
        except:
            return {
                "category": "general",
                "importance": "medium",
                "concepts": [],
                "tags": []
            }
    
    async def process_new_memory(self, content: str) -> Dict[str, Any]:
        """Process and store a new memory"""
        try:
            # Analyze content
            analysis = await self.analyze_and_categorize(content)
            
            # Create memory
            from ..database.models import MemoryCreate
            memory = MemoryCreate(
                content=content,
                category=analysis.get('category', 'general'),
                importance=analysis.get('importance', 'medium'),
                metadata={
                    'analysis': analysis,
                    'processed_at': datetime.now().isoformat()
                }
            )
            
            # Store memory
            result = await self.memory_service.create_memory(memory)
            
            return {
                'memory': result,
                'analysis': analysis
            }
            
        except Exception as e:
            logger.error(f"Error processing new memory: {e}")
            raise
    
    async def find_connections(self, memory_id: str) -> List[Dict[str, Any]]:
        """Find connections between memories"""
        try:
            memory = await self.memory_service.get_memory_by_id(memory_id)
            if not memory:
                return []
            
            # Find similar memories
            similar = await self.memory_service.get_similar_memories(memory_id, 10)
            
            connections = []
            for sim in similar:
                if sim.id != memory_id:
                    connections.append({
                        'memory_id': sim.id,
                        'content': sim.content[:100],
                        'similarity': getattr(sim, 'distance', 0.5)
                    })
            
            return connections
            
        except Exception as e:
            logger.error(f"Error finding connections: {e}")
            return []
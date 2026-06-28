import logging
from typing import List, Dict, Any
from datetime import datetime, timedelta

from ..services.memory_service import MemoryService
from ..core.memory_compression.summarizer import MemorySummarizer
from ..core.memory_compression.deduplicator import MemoryDeduplicator

logger = logging.getLogger(__name__)

class CompressionAgent:
    """Agent for memory compression operations"""
    
    def __init__(self):
        self.memory_service = MemoryService()
        self.summarizer = MemorySummarizer()
        self.deduplicator = MemoryDeduplicator()
    
    async def suggest_compression(self) -> Dict[str, Any]:
        """Analyze and suggest compression candidates"""
        try:
            all_memories = await self.memory_service.get_memories(10000, 0)
            
            # Group by category
            grouped = {}
            for memory in all_memories:
                category = memory.category
                if category not in grouped:
                    grouped[category] = []
                grouped[category].append(memory)
            
            suggestions = []
            for category, group in grouped.items():
                if len(group) > 10:
                    suggestions.append({
                        'category': category,
                        'count': len(group),
                        'candidates': group[:5]  # Top 5 candidates
                    })
            
            return {
                'total_memories': len(all_memories),
                'suggestions': suggestions,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error suggesting compression: {e}")
            raise
    
    async def compress_by_category(self, category: str, max_summaries: int = 5) -> Dict[str, Any]:
        """Compress memories in a specific category"""
        try:
            # Get memories in category
            memories = await self.memory_service.get_memories(
                limit=1000,
                offset=0,
                filters={'category': category}
            )
            
            if not memories:
                return {'message': 'No memories in this category'}
            
            # Combine contents
            combined = "\n".join([m.content for m in memories])
            
            # Generate summary
            summary = await self.summarizer.summarize(combined)
            
            # Deduplicate
            unique = self.deduplicator.deduplicate(memories)
            
            return {
                'original_count': len(memories),
                'unique_count': len(unique),
                'summary': summary,
                'category': category,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error compressing category {category}: {e}")
            raise
import logging
from typing import List, Dict, Any
from datetime import datetime, timedelta

from ..services.memory_service import MemoryService
from ..database.models import MemoryImportance

logger = logging.getLogger(__name__)

class ForgettingAgent:
    """Agent for managing forgetting strategy"""
    
    def __init__(self):
        self.memory_service = MemoryService()
    
    async def evaluate_forgetting_candidates(self, days_threshold: int = 30) -> Dict[str, Any]:
        """Evaluate which memories should be forgotten"""
        try:
            cutoff_date = datetime.now() - timedelta(days=days_threshold)
            
            all_memories = await self.memory_service.get_memories(10000, 0)
            
            candidates = []
            for memory in all_memories:
                if memory.timestamp < cutoff_date:
                    score = self._calculate_forgetting_score(memory)
                    candidates.append({
                        'memory_id': memory.id,
                        'age': (datetime.now() - memory.timestamp).days,
                        'importance': memory.importance,
                        'score': score,
                        'content_preview': memory.content[:100]
                    })
            
            # Sort by score (higher score = more likely to forget)
            candidates.sort(key=lambda x: x['score'], reverse=True)
            
            return {
                'total_candidates': len(candidates),
                'top_candidates': candidates[:10],
                'threshold_days': days_threshold,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error evaluating forgetting candidates: {e}")
            raise
    
    def _calculate_forgetting_score(self, memory) -> float:
        """Calculate forgetting score for a memory"""
        # Age factor (older = higher score)
        age_days = (datetime.now() - memory.timestamp).days
        age_score = min(age_days / 90, 1.0)  # Max at 90 days
        
        # Importance factor (less important = higher score)
        importance_scores = {
            MemoryImportance.CRITICAL: 0.1,
            MemoryImportance.HIGH: 0.3,
            MemoryImportance.MEDIUM: 0.6,
            MemoryImportance.LOW: 1.0
        }
        importance_score = importance_scores.get(memory.importance, 0.5)
        
        # Access frequency factor (less accessed = higher score)
        # For now, use a random factor
        access_score = 0.5
        
        # Combined score (weighted)
        score = (age_score * 0.4) + (importance_score * 0.4) + (access_score * 0.2)
        
        return score
    
    async def execute_forgetting(self, limit: int = 100) -> Dict[str, Any]:
        """Execute forgetting strategy"""
        try:
            # Get candidates
            evaluation = await self.evaluate_forgetting_candidates()
            
            if not evaluation['top_candidates']:
                return {'message': 'No candidates for forgetting'}
            
            forgotten = []
            for candidate in evaluation['top_candidates'][:limit]:
                # Check if should forget
                if candidate['score'] > 0.7:
                    success = await self.memory_service.delete_memory(candidate['memory_id'])
                    if success:
                        forgotten.append(candidate['memory_id'])
            
            return {
                'forgotten_count': len(forgotten),
                'remaining_candidates': len(evaluation['top_candidates']) - len(forgotten),
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error executing forgetting: {e}")
            raise
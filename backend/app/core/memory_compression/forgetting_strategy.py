import logging
from typing import Dict, Any, Optional
from datetime import datetime, timedelta

from ...database.models import MemoryResponse, MemoryImportance

logger = logging.getLogger(__name__)

class ForgettingStrategy:
    """Strategy for determining when to forget memories"""
    
    def __init__(self):
        self.importance_weights = {
            MemoryImportance.CRITICAL: 1.0,
            MemoryImportance.HIGH: 0.8,
            MemoryImportance.MEDIUM: 0.5,
            MemoryImportance.LOW: 0.2
        }
    
    def should_forget(self, memory: MemoryResponse, age_threshold_days: int = 30, importance_threshold: str = "low") -> bool:
        """Determine if a memory should be forgotten"""
        try:
            # Check age
            age_days = (datetime.now() - memory.timestamp).days
            if age_days < age_threshold_days:
                return False
            
            # Check importance
            importance_value = self.importance_weights.get(memory.importance, 0.5)
            threshold_value = self.importance_weights.get(
                MemoryImportance(importance_threshold) if importance_threshold in ['low', 'medium', 'high', 'critical'] else MemoryImportance.LOW,
                0.2
            )
            
            if importance_value > threshold_value:
                return False
            
            # Check if already compressed
            if hasattr(memory, 'status') and memory.status == "compressed":
                return False
            
            return True
            
        except Exception as e:
            logger.error(f"Error checking forgetting decision: {e}")
            return False
    
    def calculate_forgetting_score(self, memory: MemoryResponse) -> float:
        """Calculate a forgetting score for a memory (higher = more likely to forget)"""
        try:
            # Age factor (0-1)
            age_days = (datetime.now() - memory.timestamp).days
            age_score = min(age_days / 90, 1.0)  # Max at 90 days
            
            # Importance factor (0-1, higher importance = lower score)
            importance_value = self.importance_weights.get(memory.importance, 0.5)
            importance_score = 1 - importance_value
            
            # Access factor (simplified - assume less accessed = higher score)
            access_score = 0.5
            
            # Combined score (weighted)
            score = (age_score * 0.4) + (importance_score * 0.4) + (access_score * 0.2)
            
            return min(score, 1.0)
            
        except Exception as e:
            logger.error(f"Error calculating forgetting score: {e}")
            return 0.5
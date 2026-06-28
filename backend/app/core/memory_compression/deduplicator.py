import logging
from typing import List, Dict, Any
from datetime import datetime
from difflib import SequenceMatcher

from ...database.models import MemoryResponse

logger = logging.getLogger(__name__)

class MemoryDeduplicator:
    """Deduplicate similar memories"""
    
    def __init__(self, similarity_threshold: float = 0.8):
        self.similarity_threshold = similarity_threshold
    
    def deduplicate(self, memories: List[MemoryResponse]) -> List[MemoryResponse]:
        """Remove duplicate or very similar memories"""
        if len(memories) <= 1:
            return memories
        
        unique_memories = []
        processed = set()
        
        for i, memory1 in enumerate(memories):
            if memory1.id in processed:
                continue
            
            is_duplicate = False
            for j, memory2 in enumerate(memories[i+1:], i+1):
                if memory2.id in processed:
                    continue
                
                similarity = self._calculate_similarity(memory1.content, memory2.content)
                if similarity > self.similarity_threshold:
                    processed.add(memory2.id)
                    is_duplicate = True
            
            if not is_duplicate:
                unique_memories.append(memory1)
            processed.add(memory1.id)
        
        logger.info(f"Reduced {len(memories)} memories to {len(unique_memories)} unique memories")
        return unique_memories
    
    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate similarity between two texts"""
        try:
            # Use SequenceMatcher for string similarity
            matcher = SequenceMatcher(None, text1.lower(), text2.lower())
            return matcher.ratio()
        except Exception as e:
            logger.error(f"Error calculating similarity: {e}")
            return 0.0
    
    def find_duplicates(self, memories: List[MemoryResponse]) -> List[Dict[str, Any]]:
        """Find duplicate groups in memories"""
        duplicates = []
        processed = set()
        
        for i, memory1 in enumerate(memories):
            if memory1.id in processed:
                continue
            
            group = [memory1.id]
            for j, memory2 in enumerate(memories[i+1:], i+1):
                if memory2.id in processed:
                    continue
                
                similarity = self._calculate_similarity(memory1.content, memory2.content)
                if similarity > self.similarity_threshold:
                    group.append(memory2.id)
                    processed.add(memory2.id)
            
            if len(group) > 1:
                duplicates.append({
                    'original': memory1.id,
                    'duplicates': group[1:],
                    'similarity_score': similarity if len(group) > 1 else 1.0
                })
            processed.add(memory1.id)
        
        return duplicates 
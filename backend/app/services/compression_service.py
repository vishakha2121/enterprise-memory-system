from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import logging
import asyncio
from collections import Counter

from ..database.models import MemoryResponse, MemoryStatus, MemoryImportance, CompressionStats
from ..services.memory_service import MemoryService
from ..core.memory_compression.summarizer import MemorySummarizer
from ..core.memory_compression.deduplicator import MemoryDeduplicator
from ..core.memory_compression.forgetting_strategy import ForgettingStrategy
from ..utils.gemini_helper import GeminiHelper

logger = logging.getLogger(__name__)

class CompressionService:
    """Service for memory compression and forgetting"""
    
    def __init__(self):
        self.memory_service = MemoryService()
        self.summarizer = MemorySummarizer()
        self.deduplicator = MemoryDeduplicator()
        self.forgetting_strategy = ForgettingStrategy()
        self.gemini_helper = GeminiHelper()
    
    async def compress_memories(self, memory_ids: List[str] = None, threshold: int = 10) -> List[MemoryResponse]:
        """Compress memories based on threshold"""
        try:
            compressed_memories = []
            
            # Get memories to compress
            if memory_ids:
                memories = []
                for mid in memory_ids:
                    memory = await self.memory_service.get_memory_by_id(mid)
                    if memory:
                        memories.append(memory)
            else:
                # Get all memories
                all_memories = await self.memory_service.get_memories(1000, 0)
                memories = all_memories
            
            # Group memories by category for better compression
            grouped = {}
            for memory in memories:
                category = memory.category
                if category not in grouped:
                    grouped[category] = []
                grouped[category].append(memory)
            
            # Compress each group
            for category, group in grouped.items():
                if len(group) > threshold:
                    # Generate combined summary
                    combined_content = "\n".join([m.content for m in group])
                    summary = await self.summarizer.summarize(combined_content)
                    
                    # Check for duplicates
                    unique_memories = self.deduplicator.deduplicate(group)
                    
                    # Update memories with compression status
                    for memory in unique_memories[:5]:  # Keep top 5
                        memory.status = MemoryStatus.COMPRESSED
                        memory.summary = summary
                        updated = await self.memory_service.update_memory(
                            memory.id,
                            memory
                        )
                        if updated:
                            compressed_memories.append(updated)
                    
                    # Flag others for forgetting
                    for memory in unique_memories[5:]:
                        memory.status = MemoryStatus.ARCHIVED
                        await self.memory_service.update_memory(
                            memory.id,
                            memory
                        )
            
            return compressed_memories
            
        except Exception as e:
            logger.error(f"Error compressing memories: {e}")
            raise
    
    async def forget_memories(self, threshold: int = 30, importance_threshold: str = "low") -> Dict[str, Any]:
        """Forget old memories based on threshold"""
        try:
            # Get old memories
            cutoff_date = datetime.now() - timedelta(days=threshold)
            
            # Build query
            memories = await self.memory_service.get_memories(
                limit=1000,
                offset=0,
                filters={
                    "importance": importance_threshold
                }
            )
            
            # Filter by age
            old_memories = [
                m for m in memories
                if m.timestamp < cutoff_date and m.status != MemoryStatus.FORGOTTEN
            ]
            
            forgotten_count = 0
            for memory in old_memories:
                # Apply forgetting strategy
                should_forget = self.forgetting_strategy.should_forget(
                    memory,
                    threshold,
                    importance_threshold
                )
                
                if should_forget:
                    memory.status = MemoryStatus.FORGOTTEN
                    await self.memory_service.update_memory(
                        memory.id,
                        memory
                    )
                    forgotten_count += 1
            
            return {
                "forgotten_count": forgotten_count,
                "remaining_memories": len(memories) - forgotten_count,
                "threshold_days": threshold
            }
            
        except Exception as e:
            logger.error(f"Error forgetting memories: {e}")
            raise
    
    async def get_stats(self) -> CompressionStats:
        """Get compression statistics"""
        try:
            all_memories = await self.memory_service.get_memories(10000, 0)
            
            active = [m for m in all_memories if m.status == MemoryStatus.ACTIVE]
            compressed = [m for m in all_memories if m.status == MemoryStatus.COMPRESSED]
            archived = [m for m in all_memories if m.status == MemoryStatus.ARCHIVED]
            forgotten = [m for m in all_memories if m.status == MemoryStatus.FORGOTTEN]
            
            return CompressionStats(
                original_memories=len(all_memories),
                compressed_memories=len(compressed),
                compression_ratio=len(compressed) / len(all_memories) if all_memories else 0,
                space_saved=len(archived) + len(forgotten),
                oldest_memory=min([m.timestamp for m in all_memories]) if all_memories else datetime.now(),
                newest_memory=max([m.timestamp for m in all_memories]) if all_memories else datetime.now(),
                average_importance=sum([self._get_importance_score(m.importance) for m in all_memories]) / len(all_memories) if all_memories else 0
            )
            
        except Exception as e:
            logger.error(f"Error getting compression stats: {e}")
            raise
    
    async def analyze_patterns(self) -> Dict[str, Any]:
        """Analyze memory patterns for better compression"""
        try:
            all_memories = await self.memory_service.get_memories(10000, 0)
            
            # Analyze category distribution
            categories = Counter([m.category for m in all_memories])
            
            # Analyze importance distribution
            importance = Counter([m.importance for m in all_memories])
            
            # Analyze time patterns
            time_patterns = {}
            for memory in all_memories:
                hour = memory.timestamp.hour
                if hour not in time_patterns:
                    time_patterns[hour] = 0
                time_patterns[hour] += 1
            
            return {
                "category_distribution": dict(categories),
                "importance_distribution": dict(importance),
                "time_patterns": time_patterns,
                "total_memories": len(all_memories),
                "compression_recommendations": self._generate_recommendations(
                    categories,
                    importance,
                    len(all_memories)
                )
            }
            
        except Exception as e:
            logger.error(f"Error analyzing memory patterns: {e}")
            raise
    
    async def generate_summary(self, memory_id: str) -> Optional[Dict[str, Any]]:
        """Generate summary for a specific memory"""
        try:
            memory = await self.memory_service.get_memory_by_id(memory_id)
            if not memory:
                return None
            
            # Generate summary
            summary = await self.summarizer.summarize(memory.content)
            
            # Extract key points
            key_points = await self._extract_key_points(memory.content)
            
            return {
                "original_length": len(memory.content),
                "summary_length": len(summary),
                "compression_ratio": len(summary) / len(memory.content) if memory.content else 0,
                "summary": summary,
                "key_points": key_points
            }
            
        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            raise
    
    def _get_importance_score(self, importance: MemoryImportance) -> float:
        """Convert importance enum to score"""
        scores = {
            MemoryImportance.LOW: 0.25,
            MemoryImportance.MEDIUM: 0.5,
            MemoryImportance.HIGH: 0.75,
            MemoryImportance.CRITICAL: 1.0
        }
        return scores.get(importance, 0.5)
    
    async def _extract_key_points(self, content: str) -> List[str]:
        """Extract key points from content"""
        prompt = f"""
        Extract 3-5 key points from the following text:
        
        {content}
        
        Return as a list of bullet points.
        """
        
        response = await self.gemini_helper.generate_content(prompt)
        
        # Parse key points
        key_points = []
        for line in response.split('\n'):
            line = line.strip()
            if line.startswith('-') or line.startswith('•') or line.startswith('*'):
                key_points.append(line[1:].strip())
        
        return key_points[:5]  # Limit to 5 key points
    
    def _generate_recommendations(self, categories: Counter, importance: Counter, total: int) -> List[str]:
        """Generate compression recommendations"""
        recommendations = []
        
        # Category-based recommendations
        for category, count in categories.most_common(3):
            if count > 20:
                recommendations.append(
                    f"Consider compressing memories in '{category}' category ({count} memories)"
                )
        
        # Importance-based recommendations
        low_importance = importance.get(MemoryImportance.LOW, 0)
        if low_importance > 50:
            recommendations.append(
                f"Many low importance memories ({low_importance}) - consider forgetting"
            )
        
        # Size-based recommendations
        if total > 200:
            recommendations.append(
                f"High volume of memories ({total}) - implement regular compression schedule"
            )
        
        return recommendations
from fastapi import APIRouter, HTTPException, Query
from typing import List, Dict, Any
import logging

from ...services.compression_service import CompressionService
from ...database.models import CompressionStats, MemoryResponse

logger = logging.getLogger(__name__)
router = APIRouter()

compression_service = CompressionService()

@router.post("/compress", response_model=List[MemoryResponse])
async def compress_memories(
    memory_ids: List[str] = None,
    threshold: int = Query(10, gt=0)
):
    """Compress memories based on threshold"""
    try:
        result = await compression_service.compress_memories(memory_ids, threshold)
        return result
    except Exception as e:
        logger.error(f"Error compressing memories: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/forget", response_model=Dict[str, Any])
async def forget_memories(
    threshold: int = Query(30, gt=0),
    importance_threshold: str = "low"
):
    """Forget old memories based on threshold"""
    try:
        result = await compression_service.forget_memories(threshold, importance_threshold)
        return result
    except Exception as e:
        logger.error(f"Error forgetting memories: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/stats", response_model=CompressionStats)
async def get_compression_stats():
    """Get compression statistics"""
    try:
        stats = await compression_service.get_stats()
        return stats
    except Exception as e:
        logger.error(f"Error getting compression stats: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/analyze", response_model=Dict[str, Any])
async def analyze_memory_patterns():
    """Analyze memory patterns for better compression"""
    try:
        analysis = await compression_service.analyze_patterns()
        return analysis
    except Exception as e:
        logger.error(f"Error analyzing memory patterns: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/summary/{memory_id}", response_model=Dict[str, Any])
async def generate_summary(memory_id: str):
    """Generate summary for a specific memory"""
    try:
        summary = await compression_service.generate_summary(memory_id)
        if not summary:
            raise HTTPException(status_code=404, detail="Memory not found")
        return summary
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating summary: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
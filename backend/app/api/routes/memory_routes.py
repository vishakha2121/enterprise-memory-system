from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
import logging
from datetime import datetime

from ...services.memory_service import MemoryService
from ...database.models import MemoryCreate, MemoryUpdate, MemoryResponse
from ...utils.validators import validate_memory_content

logger = logging.getLogger(__name__)
router = APIRouter()

# Service instance (will be injected in production)
memory_service = MemoryService()

@router.post("/", response_model=MemoryResponse, status_code=201)
async def create_memory(memory: MemoryCreate):
    """Create a new memory entry"""
    try:
        # Validate content
        if not validate_memory_content(memory.content):
            raise HTTPException(status_code=400, detail="Invalid memory content")
        
        result = await memory_service.create_memory(memory)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error creating memory: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/", response_model=List[MemoryResponse])
async def get_memories(
    limit: int = Query(100, gt=0, le=1000),
    offset: int = Query(0, ge=0),
    category: Optional[str] = None,
    importance: Optional[str] = None,
    search: Optional[str] = None
):
    """Get all memories with pagination and filters"""
    try:
        filters = {}
        if category:
            filters["category"] = category
        if importance:
            filters["importance"] = importance
        if search:
            filters["search"] = search
        
        result = await memory_service.get_memories(limit, offset, filters)
        return result
    except Exception as e:
        logger.error(f"Error fetching memories: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/{memory_id}", response_model=MemoryResponse)
async def get_memory(memory_id: str):
    """Get a specific memory by ID"""
    try:
        result = await memory_service.get_memory_by_id(memory_id)
        if not result:
            raise HTTPException(status_code=404, detail="Memory not found")
        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching memory {memory_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.put("/{memory_id}", response_model=MemoryResponse)
async def update_memory(memory_id: str, memory_update: MemoryUpdate):
    """Update an existing memory"""
    try:
        result = await memory_service.update_memory(memory_id, memory_update)
        if not result:
            raise HTTPException(status_code=404, detail="Memory not found")
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating memory {memory_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.delete("/{memory_id}", status_code=204)
async def delete_memory(memory_id: str):
    """Delete a memory by ID"""
    try:
        success = await memory_service.delete_memory(memory_id)
        if not success:
            raise HTTPException(status_code=404, detail="Memory not found")
        return None
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting memory {memory_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/search/semantic", response_model=List[MemoryResponse])
async def semantic_search(
    query: str,
    limit: int = Query(10, gt=0, le=100)
):
    """Search memories using semantic similarity"""
    try:
        results = await memory_service.semantic_search(query, limit)
        return results
    except Exception as e:
        logger.error(f"Error performing semantic search: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/similar/{memory_id}", response_model=List[MemoryResponse])
async def get_similar_memories(
    memory_id: str,
    limit: int = Query(5, gt=0, le=50)
):
    """Get memories similar to a given memory"""
    try:
        results = await memory_service.get_similar_memories(memory_id, limit)
        return results
    except Exception as e:
        logger.error(f"Error getting similar memories: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/{memory_id}/compress", response_model=MemoryResponse)
async def compress_memory(memory_id: str):
    """Compress a specific memory"""
    try:
        result = await memory_service.compress_memory(memory_id)
        if not result:
            raise HTTPException(status_code=404, detail="Memory not found")
        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error compressing memory {memory_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/stats/importance", response_model=List[dict])
async def get_importance_stats():
    """Get memory importance statistics"""
    try:
        stats = await memory_service.get_importance_stats()
        return stats
    except Exception as e:
        logger.error(f"Error getting importance stats: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
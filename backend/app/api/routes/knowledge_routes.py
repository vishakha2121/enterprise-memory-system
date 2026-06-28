from fastapi import APIRouter, HTTPException, Body
from typing import List, Dict, Any
import logging

from ...services.knowledge_service import KnowledgeService
from ...database.models import KnowledgeNode, KnowledgeEdge, MemoryGraph

logger = logging.getLogger(__name__)
router = APIRouter()

knowledge_service = KnowledgeService()

@router.post("/nodes", response_model=KnowledgeNode)
async def create_node(node: KnowledgeNode):
    """Create a knowledge graph node"""
    try:
        result = await knowledge_service.create_node(node)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error creating knowledge node: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/edges", response_model=KnowledgeEdge)
async def create_edge(edge: KnowledgeEdge):
    """Create a knowledge graph edge"""
    try:
        result = await knowledge_service.create_edge(edge)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error creating knowledge edge: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/graph/{memory_id}", response_model=MemoryGraph)
async def get_knowledge_graph(
    memory_id: str,
    depth: int = 2
):
    """Get knowledge graph for a memory"""
    try:
        result = await knowledge_service.get_graph(memory_id, depth)
        if not result:
            raise HTTPException(status_code=404, detail="Memory not found")
        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting knowledge graph: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/nodes/{node_id}", response_model=KnowledgeNode)
async def get_node(node_id: str):
    """Get a specific knowledge node"""
    try:
        result = await knowledge_service.get_node(node_id)
        if not result:
            raise HTTPException(status_code=404, detail="Node not found")
        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting node {node_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/search", response_model=List[Dict[str, Any]])
async def search_knowledge(
    query: str,
    node_type: str = None,
    limit: int = 20
):
    """Search knowledge graph"""
    try:
        results = await knowledge_service.search(query, node_type, limit)
        return results
    except Exception as e:
        logger.error(f"Error searching knowledge: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/extract", response_model=List[KnowledgeNode])
async def extract_knowledge(content: str = Body(...)):
    """Extract knowledge from text content"""
    try:
        nodes = await knowledge_service.extract_from_text(content)
        return nodes
    except Exception as e:
        logger.error(f"Error extracting knowledge: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.delete("/nodes/{node_id}", status_code=204)
async def delete_node(node_id: str):
    """Delete a knowledge node"""
    try:
        success = await knowledge_service.delete_node(node_id)
        if not success:
            raise HTTPException(status_code=404, detail="Node not found")
        return None
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting node {node_id}: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/stats", response_model=Dict[str, Any])
async def get_knowledge_stats():
    """Get knowledge graph statistics"""
    try:
        stats = await knowledge_service.get_stats()
        return stats
    except Exception as e:
        logger.error(f"Error getting knowledge stats: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")
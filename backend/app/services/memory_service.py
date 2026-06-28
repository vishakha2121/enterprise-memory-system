import uuid
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import logging
import asyncio
from concurrent.futures import ThreadPoolExecutor

from ..database.models import MemoryCreate, MemoryUpdate, MemoryResponse, MemoryImportance
from ..database.neo4j_connection import neo4j_manager
from ..database.chromadb_connection import chromadb_manager
from ..utils.embeddings import EmbeddingGenerator
from ..utils.text_processor import TextProcessor
from ..core.memory_compression.summarizer import MemorySummarizer

logger = logging.getLogger(__name__)

class MemoryService:
    """Service for managing memory operations"""
    
    def __init__(self):
        self.executor = ThreadPoolExecutor(max_workers=4)
        self.embedding_generator = EmbeddingGenerator()
        self.text_processor = TextProcessor()
        self.summarizer = MemorySummarizer()
        self._cache = {}
    
    async def create_memory(self, memory_data: MemoryCreate) -> MemoryResponse:
        """Create a new memory entry"""
        try:
            # Generate unique ID
            memory_id = str(uuid.uuid4())
            
            # Process content
            processed_content = self.text_processor.process(memory_data.content)
            
            # Generate embedding
            embedding = await self.embedding_generator.generate_embedding(processed_content)
            
            # Prepare memory data
            memory_dict = memory_data.dict()
            memory_dict['id'] = memory_id
            memory_dict['content'] = processed_content
            
            # Store in Neo4j
            neo4j_result = await neo4j_manager.create_memory_node(memory_dict)
            
            # Store in ChromaDB
            chroma_id = chromadb_manager.add_embeddings(
                documents=[processed_content],
                embeddings=[embedding],
                metadatas=[{
                    'memory_id': memory_id,
                    'timestamp': datetime.now().isoformat(),
                    'importance': memory_data.importance
                }],
                ids=[memory_id]
            )
            
            # Generate summary if needed
            summary = None
            if len(processed_content) > 500:
                summary = await self.summarizer.summarize(processed_content)
            
            memory_dict['summary'] = summary
            
            return MemoryResponse(**memory_dict)
            
        except Exception as e:
            logger.error(f"Error creating memory: {e}")
            raise
    
    async def get_memories(self, limit: int, offset: int, filters: Dict[str, Any] = None) -> List[MemoryResponse]:
        """Get memories with pagination and filters"""
        try:
            # Build query
            query = "MATCH (m:Memory) RETURN m ORDER BY m.timestamp DESC SKIP $offset LIMIT $limit"
            
            if filters:
                # Add filters to query
                filter_clauses = []
                params = {"offset": offset, "limit": limit}
                
                if "category" in filters:
                    filter_clauses.append("m.category = $category")
                    params["category"] = filters["category"]
                
                if "importance" in filters:
                    filter_clauses.append("m.importance = $importance")
                    params["importance"] = filters["importance"]
                
                if "search" in filters:
                    filter_clauses.append("m.content CONTAINS $search")
                    params["search"] = filters["search"]
                
                if filter_clauses:
                    query = f"MATCH (m:Memory) WHERE {' AND '.join(filter_clauses)} RETURN m ORDER BY m.timestamp DESC SKIP $offset LIMIT $limit"
                else:
                    query = f"MATCH (m:Memory) RETURN m ORDER BY m.timestamp DESC SKIP $offset LIMIT $limit"
            
            # Execute query
            result = await neo4j_manager.execute_query(query, {"offset": offset, "limit": limit, **params} if 'params' in locals() else {"offset": offset, "limit": limit})
            
            memories = []
            for record in result:
                memory_data = record['m']
                memories.append(MemoryResponse(**memory_data))
            
            return memories
            
        except Exception as e:
            logger.error(f"Error fetching memories: {e}")
            raise
    
    async def get_memory_by_id(self, memory_id: str) -> Optional[MemoryResponse]:
        """Get a specific memory by ID"""
        try:
            # Check cache first
            if memory_id in self._cache:
                return self._cache[memory_id]
            
            query = "MATCH (m:Memory {id: $id}) RETURN m"
            result = await neo4j_manager.execute_query(query, {"id": memory_id})
            
            if not result:
                return None
            
            memory_data = result[0]['m']
            
            # Get related memories
            related = await neo4j_manager.get_related_memories(memory_id, 1)
            related_ids = [r['id'] for r in related if r['id'] != memory_id]
            
            memory_response = MemoryResponse(
                **memory_data,
                related_memories=related_ids
            )
            
            # Cache the result
            self._cache[memory_id] = memory_response
            
            return memory_response
            
        except Exception as e:
            logger.error(f"Error fetching memory {memory_id}: {e}")
            raise
    
    async def update_memory(self, memory_id: str, memory_update: MemoryUpdate) -> Optional[MemoryResponse]:
        """Update an existing memory"""
        try:
            # Get existing memory
            existing = await self.get_memory_by_id(memory_id)
            if not existing:
                return None
            
            # Prepare update data
            update_data = memory_update.dict(exclude_unset=True)
            
            if 'content' in update_data:
                # Process new content
                update_data['content'] = self.text_processor.process(update_data['content'])
                
                # Update embedding
                embedding = await self.embedding_generator.generate_embedding(update_data['content'])
                chromadb_manager.update_embeddings(
                    ids=[memory_id],
                    documents=[update_data['content']],
                    embeddings=[embedding]
                )
            
            # Build update query
            query = """
            MATCH (m:Memory {id: $id})
            SET m += $updates
            RETURN m
            """
            
            result = await neo4j_manager.execute_query(
                query,
                {"id": memory_id, "updates": update_data}
            )
            
            if not result:
                return None
            
            # Clear cache
            if memory_id in self._cache:
                del self._cache[memory_id]
            
            memory_data = result[0]['m']
            return MemoryResponse(**memory_data)
            
        except Exception as e:
            logger.error(f"Error updating memory {memory_id}: {e}")
            raise
    
    async def delete_memory(self, memory_id: str) -> bool:
        """Delete a memory by ID"""
        try:
            # Delete from Neo4j
            query = "MATCH (m:Memory {id: $id}) DETACH DELETE m"
            await neo4j_manager.execute_query(query, {"id": memory_id})
            
            # Delete from ChromaDB
            chromadb_manager.delete_embeddings([memory_id])
            
            # Clear cache
            if memory_id in self._cache:
                del self._cache[memory_id]
            
            return True
            
        except Exception as e:
            logger.error(f"Error deleting memory {memory_id}: {e}")
            raise
    
    async def semantic_search(self, query: str, limit: int = 10) -> List[MemoryResponse]:
        """Search memories using semantic similarity"""
        try:
            # Generate query embedding
            query_embedding = await self.embedding_generator.generate_embedding(query)
            
            # Search in ChromaDB
            results = chromadb_manager.search_similar(query_embedding, limit)
            
            if not results:
                return []
            
            # Get full memory data
            memories = []
            for result in results:
                memory_id = result['metadata']['memory_id']
                memory = await self.get_memory_by_id(memory_id)
                if memory:
                    memory.distance = result['distance']  # Add similarity score
                    memories.append(memory)
            
            return memories
            
        except Exception as e:
            logger.error(f"Error performing semantic search: {e}")
            raise
    
    async def get_similar_memories(self, memory_id: str, limit: int = 5) -> List[MemoryResponse]:
        """Get memories similar to a given memory"""
        try:
            # Get the memory
            memory = await self.get_memory_by_id(memory_id)
            if not memory:
                return []
            
            # Search with memory content
            return await self.semantic_search(memory.content, limit)
            
        except Exception as e:
            logger.error(f"Error getting similar memories: {e}")
            raise
    
    async def compress_memory(self, memory_id: str) -> Optional[MemoryResponse]:
        """Compress a specific memory"""
        try:
            memory = await self.get_memory_by_id(memory_id)
            if not memory:
                return None
            
            # Generate summary
            summary = await self.summarizer.summarize(memory.content)
            
            # Update memory with summary
            update_data = MemoryUpdate(
                summary=summary,
                status="compressed"
            )
            
            return await self.update_memory(memory_id, update_data)
            
        except Exception as e:
            logger.error(f"Error compressing memory {memory_id}: {e}")
            raise
    
    async def get_importance_stats(self) -> List[Dict[str, Any]]:
        """Get memory importance statistics"""
        try:
            query = """
            MATCH (m:Memory)
            RETURN m.importance as importance, count(*) as count
            GROUP BY m.importance
            """
            result = await neo4j_manager.execute_query(query)
            return result
            
        except Exception as e:
            logger.error(f"Error getting importance stats: {e}")
            raise
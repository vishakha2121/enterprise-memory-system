from typing import List, Dict, Any, Optional
import logging
import numpy as np

from ..database.chromadb_connection import chromadb_manager
from ..utils.embeddings import EmbeddingGenerator

logger = logging.getLogger(__name__)

class VectorService:
    """Service for vector operations"""
    
    def __init__(self):
        self.embedding_generator = EmbeddingGenerator()
    
    async def add_document(self, document: str, metadata: Dict[str, Any] = None) -> str:
        """Add a document to vector database"""
        try:
            # Generate embedding
            embedding = await self.embedding_generator.generate_embedding(document)
            
            # Add to ChromaDB
            ids = chromadb_manager.add_embeddings(
                documents=[document],
                embeddings=[embedding],
                metadatas=[metadata or {}]
            )
            
            return ids[0] if ids else None
            
        except Exception as e:
            logger.error(f"Error adding document to vector DB: {e}")
            raise
    
    async def search_similar(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search for similar documents"""
        try:
            # Generate query embedding
            query_embedding = await self.embedding_generator.generate_embedding(query)
            
            # Search in ChromaDB
            results = chromadb_manager.search_similar(query_embedding, limit)
            
            return results
            
        except Exception as e:
            logger.error(f"Error searching vector DB: {e}")
            raise
    
    async def delete_document(self, doc_id: str) -> bool:
        """Delete a document from vector database"""
        try:
            return chromadb_manager.delete_embeddings([doc_id])
            
        except Exception as e:
            logger.error(f"Error deleting document from vector DB: {e}")
            raise
    
    async def update_document(self, doc_id: str, document: str, metadata: Dict[str, Any] = None) -> bool:
        """Update a document in vector database"""
        try:
            # Generate new embedding
            embedding = await self.embedding_generator.generate_embedding(document)
            
            # Update in ChromaDB
            return chromadb_manager.update_embeddings(
                ids=[doc_id],
                documents=[document],
                embeddings=[embedding],
                metadatas=[metadata or {}]
            )
            
        except Exception as e:
            logger.error(f"Error updating document in vector DB: {e}")
            raise
    
    async def get_stats(self) -> Dict[str, Any]:
        """Get vector database statistics"""
        try:
            stats = chromadb_manager.get_collection_stats()
            return stats
            
        except Exception as e:
            logger.error(f"Error getting vector DB stats: {e}")
            raise
    
    async def batch_add_documents(self, documents: List[str], metadatas: List[Dict[str, Any]] = None) -> List[str]:
        """Add multiple documents in batch"""
        try:
            # Generate embeddings in batch
            embeddings = await self.embedding_generator.generate_embeddings(documents)
            
            # Add to ChromaDB
            ids = chromadb_manager.add_embeddings(
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas or [{}] * len(documents)
            )
            
            return ids
            
        except Exception as e:
            logger.error(f"Error batch adding documents: {e}")
            raise
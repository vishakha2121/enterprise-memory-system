import chromadb
from chromadb.config import Settings as ChromaSettings
from typing import List, Dict, Any, Optional
import logging
import uuid
from ..config import settings

logger = logging.getLogger(__name__)

class ChromaDBManager:
    """ChromaDB connection manager for vector storage"""
    
    def __init__(self):
        self.client = None
        self.collection = None
        self._connected = False
        self.collection_name = "memory_embeddings"
    
    async def connect(self) -> None:
        """Initialize ChromaDB connection"""
        try:
            chroma_settings = ChromaSettings(
                chroma_db_impl="duckdb+parquet",
                persist_directory=settings.CHROMA_DB_PATH,
                anonymized_telemetry=False
            )
            
            self.client = chromadb.Client(chroma_settings)
            
            # Create or get collection
            try:
                self.collection = self.client.get_collection(self.collection_name)
                logger.info(f"Connected to existing ChromaDB collection: {self.collection_name}")
            except:
                self.collection = self.client.create_collection(
                    name=self.collection_name,
                    metadata={"hnsw:space": "cosine"}
                )
                logger.info(f"Created new ChromaDB collection: {self.collection_name}")
            
            self._connected = True
            logger.info("Connected to ChromaDB")
        except Exception as e:
            logger.error(f"Failed to connect to ChromaDB: {e}")
            raise
    
    async def disconnect(self) -> None:
        """Disconnect from ChromaDB"""
        if self.client:
            self.client = None
            self._connected = False
            logger.info("Disconnected from ChromaDB")
    
    def is_connected(self) -> bool:
        """Check if connected to ChromaDB"""
        return self._connected and self.client is not None
    
    def add_embeddings(
        self,
        documents: List[str],
        embeddings: List[List[float]],
        metadatas: List[Dict[str, Any]] = None,
        ids: List[str] = None
    ) -> List[str]:
        """Add embeddings to the vector database"""
        if not self.is_connected():
            raise ConnectionError("Not connected to ChromaDB")
        
        if ids is None:
            ids = [str(uuid.uuid4()) for _ in range(len(documents))]
        
        if metadatas is None:
            metadatas = [{} for _ in range(len(documents))]
        
        try:
            self.collection.add(
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas,
                ids=ids
            )
            logger.info(f"Added {len(documents)} embeddings to ChromaDB")
            return ids
        except Exception as e:
            logger.error(f"Failed to add embeddings: {e}")
            raise
    
    def search_similar(
        self,
        query_embedding: List[float],
        n_results: int = 5,
        where: Dict[str, Any] = None
    ) -> List[Dict[str, Any]]:
        """Search for similar embeddings"""
        if not self.is_connected():
            raise ConnectionError("Not connected to ChromaDB")
        
        try:
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results,
                where=where
            )
            
            formatted_results = []
            for i in range(len(results['ids'][0])):
                formatted_results.append({
                    'id': results['ids'][0][i],
                    'document': results['documents'][0][i],
                    'metadata': results['metadatas'][0][i],
                    'distance': results['distances'][0][i]
                })
            
            return formatted_results
        except Exception as e:
            logger.error(f"Failed to search embeddings: {e}")
            return []
    
    def delete_embeddings(self, ids: List[str]) -> bool:
        """Delete embeddings by ID"""
        if not self.is_connected():
            raise ConnectionError("Not connected to ChromaDB")
        
        try:
            self.collection.delete(ids=ids)
            logger.info(f"Deleted {len(ids)} embeddings from ChromaDB")
            return True
        except Exception as e:
            logger.error(f"Failed to delete embeddings: {e}")
            return False
    
    def update_embeddings(
        self,
        ids: List[str],
        documents: List[str] = None,
        embeddings: List[List[float]] = None,
        metadatas: List[Dict[str, Any]] = None
    ) -> bool:
        """Update existing embeddings"""
        if not self.is_connected():
            raise ConnectionError("Not connected to ChromaDB")
        
        try:
            self.collection.update(
                ids=ids,
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas
            )
            logger.info(f"Updated {len(ids)} embeddings in ChromaDB")
            return True
        except Exception as e:
            logger.error(f"Failed to update embeddings: {e}")
            return False
    
    def get_collection_stats(self) -> Dict[str, Any]:
        """Get statistics about the collection"""
        if not self.is_connected():
            return {"count": 0}
        
        try:
            count = self.collection.count()
            return {
                "count": count,
                "name": self.collection_name
            }
        except Exception as e:
            logger.error(f"Failed to get collection stats: {e}")
            return {"count": 0}

# Singleton instance
chromadb_manager = ChromaDBManager()
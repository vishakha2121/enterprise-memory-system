import numpy as np
from typing import List, Optional
import logging
import asyncio

try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    SentenceTransformer = None

logger = logging.getLogger(__name__)

class EmbeddingGenerator:
    """Generate embeddings for text using sentence transformers"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = None
        self.model_name = model_name
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize the sentence transformer model"""
        try:
            if SentenceTransformer is not None:
                self.model = SentenceTransformer(self.model_name)
                logger.info(f"Initialized sentence transformer model: {self.model_name}")
            else:
                logger.warning("sentence-transformers not installed. Using dummy embeddings.")
        except Exception as e:
            logger.error(f"Failed to load sentence transformer model: {e}")
            self.model = None
    
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for a single text"""
        if not self.model:
            return [0.0] * 384
        
        try:
            # Run in thread pool for async support
            loop = asyncio.get_event_loop()
            embedding = await loop.run_in_executor(
                None,
                self._generate_embedding_sync,
                text
            )
            return embedding
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            return [0.0] * 384
    
    def _generate_embedding_sync(self, text: str) -> List[float]:
        """Synchronous embedding generation"""
        try:
            embedding = self.model.encode(text, normalize_embeddings=True)
            return embedding.tolist()
        except Exception as e:
            logger.error(f"Error in synchronous embedding generation: {e}")
            raise
    
    async def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts"""
        if not self.model:
            return [[0.0] * 384 for _ in texts]
        
        try:
            loop = asyncio.get_event_loop()
            embeddings = await loop.run_in_executor(
                None,
                self._generate_embeddings_sync,
                texts
            )
            return embeddings
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            return [[0.0] * 384 for _ in texts]
    
    def _generate_embeddings_sync(self, texts: List[str]) -> List[List[float]]:
        """Synchronous batch embedding generation"""
        try:
            embeddings = self.model.encode(texts, normalize_embeddings=True)
            return embeddings.tolist()
        except Exception as e:
            logger.error(f"Error in synchronous batch embedding generation: {e}")
            raise
    
    def get_dimension(self) -> int:
        """Get the dimension of the embeddings"""
        if self.model:
            return self.model.get_sentence_embedding_dimension()
        return 384  # Default for MiniLM-L6-v2
import google.generativeai as genai
import logging
from typing import Optional, List, Dict, Any
import asyncio
from ..config import settings

logger = logging.getLogger(__name__)

class GeminiHelper:
    """Helper class for Gemini API interactions"""
    
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model = None
        self._initialized = False
        
        if self.api_key:
            self._initialize()
        else:
            logger.warning("Gemini API key not found. AI features will be limited.")
    
    def _initialize(self):
        """Initialize Gemini API"""
        try:
            genai.configure(api_key=self.api_key)
            
            # Use a model that works well with CPU
            self.model = genai.GenerativeModel('gemini-pro')
            self._initialized = True
            logger.info("Gemini API initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize Gemini API: {e}")
            self._initialized = False
    
    async def generate_content(self, prompt: str, max_tokens: int = 500) -> str:
        """Generate content using Gemini API"""
        if not self._initialized:
            return self._fallback_response(prompt)
        
        try:
            # Run in thread pool for async support
            loop = asyncio.get_event_loop()
            response = await loop.run_in_executor(
                None,
                self._generate_sync,
                prompt,
                max_tokens
            )
            return response
        except Exception as e:
            logger.error(f"Error generating content with Gemini: {e}")
            return self._fallback_response(prompt)
    
    def _generate_sync(self, prompt: str, max_tokens: int) -> str:
        """Synchronous generation with Gemini"""
        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=max_tokens,
                    temperature=0.7,
                    top_p=0.9,
                )
            )
            return response.text
        except Exception as e:
            logger.error(f"Error in synchronous generation: {e}")
            raise
    
    async def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for texts using Gemini"""
        if not self._initialized:
            return [[0.0] * 768 for _ in texts]  # Return dummy embeddings
        
        try:
            # For now, use a fallback as Gemini embeddings might not be available
            # In production, you might want to use a different model for embeddings
            from sentence_transformers import SentenceTransformer
            model = SentenceTransformer('all-MiniLM-L6-v2')
            embeddings = model.encode(texts)
            return embeddings.tolist()
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            return [[0.0] * 384 for _ in texts]
    
    def _fallback_response(self, prompt: str) -> str:
        """Return a fallback response when Gemini is unavailable"""
        logger.warning("Using fallback response for prompt")
        return "I'm currently operating in limited mode. Please check the Gemini API configuration."
    
    def is_available(self) -> bool:
        """Check if Gemini API is available"""
        return self._initialized and self.api_key is not None
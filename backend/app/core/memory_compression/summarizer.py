import logging
from typing import List, Dict, Any, Optional
import asyncio

from ...utils.gemini_helper import GeminiHelper
from ...utils.text_processor import TextProcessor

logger = logging.getLogger(__name__)

class MemorySummarizer:
    """Summarize memory content"""
    
    def __init__(self):
        self.gemini_helper = GeminiHelper()
        self.text_processor = TextProcessor()
    
    async def summarize(self, content: str, max_length: int = 200) -> str:
        """Generate a summary of the content"""
        try:
            if len(content) <= 200:
                return content
            
            # Truncate content if too long
            if len(content) > 2000:
                content = content[:2000]
            
            # Process content
            processed = self.text_processor.process(content)
            
            # Generate summary with Gemini
            prompt = f"""
            Summarize the following content in {max_length} words or less.
            Focus on the key points and main ideas.
            
            Content: {processed}
            
            Summary:
            """
            
            summary = await self.gemini_helper.generate_content(prompt, max_tokens=300)
            
            # Ensure summary isn't too long
            if len(summary) > max_length * 1.5:
                summary = summary[:max_length]
            
            return summary
            
        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            # Fallback: return first 200 characters
            return content[:200] + "..."
    
    async def summarize_batch(self, contents: List[str], max_length: int = 200) -> List[str]:
        """Summarize multiple contents in batch"""
        try:
            summaries = []
            for content in contents:
                summary = await self.summarize(content, max_length)
                summaries.append(summary)
            return summaries
        except Exception as e:
            logger.error(f"Error in batch summarization: {e}")
            return [c[:200] + "..." for c in contents]
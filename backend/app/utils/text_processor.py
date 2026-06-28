import re
import nltk
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class TextProcessor:
    """Text processing utilities"""
    
    def __init__(self):
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt')
        self.stopwords = set(nltk.corpus.stopwords.words('english'))
    
    def process(self, text: str) -> str:
        """Process text for storage and analysis"""
        if not text:
            return ""
        
        # Clean text
        cleaned = self._clean_text(text)
        
        # Remove extra whitespace
        cleaned = ' '.join(cleaned.split())
        
        return cleaned
    
    def _clean_text(self, text: str) -> str:
        """Clean text by removing special characters and normalizing"""
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', text)
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove special characters but keep punctuation
        text = re.sub(r'[^\w\s.,!?;:-]', ' ', text)
        
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()
    
    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into sentences"""
        try:
            return nltk.sent_tokenize(text)
        except Exception as e:
            logger.error(f"Error tokenizing text: {e}")
            return text.split('.')
    
    def extract_keywords(self, text: str, limit: int = 10) -> List[str]:
        """Extract keywords from text"""
        # Simple keyword extraction (can be enhanced)
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
        word_freq = {}
        for word in words:
            if word not in self.stopwords:
                word_freq[word] = word_freq.get(word, 0) + 1
        
        # Sort by frequency
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, freq in sorted_words[:limit]]
    
    def chunk_text(self, text: str, max_chunk_size: int = 500) -> List[str]:
        """Split text into chunks"""
        sentences = self.tokenize(text)
        chunks = []
        current_chunk = []
        current_size = 0
        
        for sentence in sentences:
            sentence_size = len(sentence.split())
            if current_size + sentence_size > max_chunk_size and current_chunk:
                chunks.append(' '.join(current_chunk))
                current_chunk = []
                current_size = 0
            
            current_chunk.append(sentence)
            current_size += sentence_size
        
        if current_chunk:
            chunks.append(' '.join(current_chunk))
        
        return chunks
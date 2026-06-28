"""
Memory compression package
Contains summarization, deduplication, and forgetting strategies
"""

from .summarizer import MemorySummarizer
from .deduplicator import MemoryDeduplicator
from .forgetting_strategy import ForgettingStrategy

__all__ = [
    'MemorySummarizer',
    'MemoryDeduplicator',
    'ForgettingStrategy'
]
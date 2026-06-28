"""
Agent package for AI Memory OS
Contains specialized agents for different tasks
"""

from .memory_agent import MemoryAgent
from .compression_agent import CompressionAgent
from .forgetting_agent import ForgettingAgent

__all__ = [
    'MemoryAgent',
    'CompressionAgent',
    'ForgettingAgent'
]
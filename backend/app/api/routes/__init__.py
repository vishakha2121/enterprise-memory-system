"""
API Routes package
"""

from . import memory_routes
from . import knowledge_routes
from . import compression_routes
from . import agent_routes

__all__ = [
    'memory_routes',
    'knowledge_routes',
    'compression_routes',
    'agent_routes'
]
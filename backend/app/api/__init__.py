"""
API package for AI Memory OS
Contains route handlers and schemas
"""

from .routes import (
    memory_routes,
    knowledge_routes,
    compression_routes,
    agent_routes
)

__all__ = [
    'memory_routes',
    'knowledge_routes',
    'compression_routes',
    'agent_routes'
]
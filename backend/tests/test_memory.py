import pytest
from unittest.mock import AsyncMock, MagicMock
from datetime import datetime

from ..services.memory_service import MemoryService
from ..database.models import MemoryCreate, MemoryImportance

@pytest.fixture
def memory_service():
    service = MemoryService()
    service._cache = {}
    return service

@pytest.mark.asyncio
async def test_create_memory(memory_service):
    # Create a test memory
    memory_data = MemoryCreate(
        content="This is a test memory for the AI Memory OS.",
        importance=MemoryImportance.MEDIUM,
        category="test"
    )
    
    # Mock the database connections
    memory_service.embedding_generator.generate_embedding = AsyncMock(return_value=[0.1, 0.2, 0.3])
    memory_service.summarizer.summarize = AsyncMock(return_value="Test summary")
    
    # Create the memory
    result = await memory_service.create_memory(memory_data)
    
    # Assertions
    assert result is not None
    assert result.content == "This is a test memory for the AI Memory OS."
    assert result.importance == MemoryImportance.MEDIUM
    assert result.category == "test"

@pytest.mark.asyncio
async def test_get_memory_by_id(memory_service):
    # Mock the database response
    test_id = "test-123"
    test_memory = {
        'id': test_id,
        'content': 'Test content',
        'summary': 'Test summary',
        'timestamp': datetime.now(),
        'importance': MemoryImportance.MEDIUM,
        'category': 'test',
        'metadata': {},
        'status': 'active'
    }
    
    memory_service._cache[test_id] = test_memory
    
    # Get the memory
    result = await memory_service.get_memory_by_id(test_id)
    
    # Assertions
    assert result is not None
    assert result.id == test_id
    assert result.content == 'Test content'
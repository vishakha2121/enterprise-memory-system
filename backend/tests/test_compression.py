import pytest
from unittest.mock import AsyncMock, MagicMock
from datetime import datetime, timedelta

from ..services.compression_service import CompressionService
from ..database.models import MemoryResponse, MemoryImportance

@pytest.fixture
def compression_service():
    service = CompressionService()
    return service

@pytest.mark.asyncio
async def test_compress_memories(compression_service):
    # Create test memories
    test_memories = [
        MemoryResponse(
            id=f"test-{i}",
            content=f"Test memory {i}" * 50,
            timestamp=datetime.now() - timedelta(days=i),
            importance=MemoryImportance.MEDIUM,
            category="test"
        )
        for i in range(15)
    ]
    
    # Mock services
    compression_service.memory_service.get_memory_by_id = AsyncMock(side_effect=lambda x: next((m for m in test_memories if m.id == x), None))
    compression_service.memory_service.update_memory = AsyncMock(side_effect=lambda x, y: y)
    compression_service.summarizer.summarize = AsyncMock(return_value="Compressed summary")
    compression_service.deduplicator.deduplicate = MagicMock(return_value=test_memories)
    
    # Compress memories
    result = await compression_service.compress_memories()
    
    # Assertions
    assert len(result) > 0

@pytest.mark.asyncio
async def test_get_stats(compression_service):
    # Mock the memory service to return test data
    test_memories = [
        MemoryResponse(
            id=f"test-{i}",
            content=f"Test memory {i}",
            timestamp=datetime.now() - timedelta(days=i),
            importance=MemoryImportance.MEDIUM,
            category="test",
            status="active" if i % 2 == 0 else "compressed"
        )
        for i in range(10)
    ]
    
    compression_service.memory_service.get_memories = AsyncMock(return_value=test_memories)
    
    # Get stats
    stats = await compression_service.get_stats()
    
    # Assertions
    assert stats is not None
    assert stats.original_memories == 10
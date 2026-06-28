import pytest
from unittest.mock import AsyncMock, MagicMock

from ..services.knowledge_service import KnowledgeService
from ..database.models import KnowledgeNode, KnowledgeEdge

@pytest.fixture
def knowledge_service():
    service = KnowledgeService()
    return service

@pytest.mark.asyncio
async def test_create_node(knowledge_service):
    # Create a test node
    node = KnowledgeNode(
        id="test-node-1",
        label="Test Entity",
        type="entity",
        properties={"source": "test"}
    )
    
    # Mock the database
    knowledge_service.gemini_helper.generate_content = AsyncMock(return_value='{"entities": [], "relationships": []}')
    
    # Create the node
    result = await knowledge_service.create_node(node)
    
    # Assertions
    assert result is not None
    assert result.id == "test-node-1"
    assert result.label == "Test Entity"
    assert result.type == "entity"

@pytest.mark.asyncio
async def test_extract_from_text(knowledge_service):
    # Test text
    text = "John works at Google as a software engineer."
    
    # Mock the response
    knowledge_service.gemini_helper.generate_content = AsyncMock(return_value='{"entities": [{"id": "e1", "label": "John", "type": "person"}, {"id": "e2", "label": "Google", "type": "organization"}], "relationships": [{"source": "e1", "target": "e2", "relation": "works_at"}]}')
    
    # Extract knowledge
    result = await knowledge_service.extract_from_text(text)
    
    # Assertions
    assert len(result) > 0
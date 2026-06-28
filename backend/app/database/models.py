from datetime import datetime
from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
from enum import Enum

class MemoryStatus(str, Enum):
    ACTIVE = "active"
    COMPRESSED = "compressed"
    ARCHIVED = "archived"
    FORGOTTEN = "forgotten"

class MemoryImportance(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class MemoryBase(BaseModel):
    """Base memory model"""
    id: str = Field(..., description="Unique memory identifier")
    content: str = Field(..., description="Memory content text")
    summary: Optional[str] = Field(None, description="Compressed summary")
    timestamp: datetime = Field(default_factory=datetime.now)
    importance: MemoryImportance = Field(default=MemoryImportance.MEDIUM)
    category: str = Field(default="general")
    metadata: Dict[str, Any] = Field(default_factory=dict)
    status: MemoryStatus = Field(default=MemoryStatus.ACTIVE)

class MemoryCreate(MemoryBase):
    """Model for creating new memory"""
    pass

class MemoryUpdate(BaseModel):
    """Model for updating existing memory"""
    content: Optional[str] = None
    summary: Optional[str] = None
    importance: Optional[MemoryImportance] = None
    category: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None
    status: Optional[MemoryStatus] = None

class MemoryResponse(MemoryBase):
    """Memory response model"""
    vector_id: Optional[str] = None
    related_memories: List[str] = Field(default_factory=list)
    compression_score: Optional[float] = None

class KnowledgeNode(BaseModel):
    """Knowledge graph node model"""
    id: str = Field(..., description="Node identifier")
    label: str = Field(..., description="Node label")
    properties: Dict[str, Any] = Field(default_factory=dict)
    type: str = Field(default="entity")  # entity, concept, event, etc.

class KnowledgeEdge(BaseModel):
    """Knowledge graph edge model"""
    id: str = Field(..., description="Edge identifier")
    source: str = Field(..., description="Source node ID")
    target: str = Field(..., description="Target node ID")
    relation: str = Field(..., description="Relationship type")
    properties: Dict[str, Any] = Field(default_factory=dict)

class MemoryGraph(BaseModel):
    """Complete memory graph model"""
    nodes: List[KnowledgeNode]
    edges: List[KnowledgeEdge]
    metadata: Dict[str, Any] = Field(default_factory=dict)

class CompressionStats(BaseModel):
    """Compression statistics model"""
    original_memories: int
    compressed_memories: int
    compression_ratio: float
    space_saved: float
    oldest_memory: datetime
    newest_memory: datetime
    average_importance: float

class AgentMessage(BaseModel):
    """Agent message model"""
    role: str = Field(..., description="Message role: user, assistant, system")
    content: str = Field(..., description="Message content")
    timestamp: datetime = Field(default_factory=datetime.now)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class AgentResponse(BaseModel):
    """Agent response model"""
    message: str
    context_used: List[str] = Field(default_factory=list)
    confidence: float = Field(default=0.0)
    related_memories: List[str] = Field(default_factory=list)
    timestamp: datetime = Field(default_factory=datetime.now)
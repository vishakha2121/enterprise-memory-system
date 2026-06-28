from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from ...database.models import MemoryImportance, MemoryStatus

class MemoryCreateSchema(BaseModel):
    """Schema for creating a new memory"""
    content: str = Field(..., min_length=1, max_length=10000)
    summary: Optional[str] = Field(None, max_length=1000)
    importance: MemoryImportance = Field(default=MemoryImportance.MEDIUM)
    category: str = Field(default="general", max_length=50)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    
    @validator('content')
    def validate_content(cls, v):
        if not v.strip():
            raise ValueError('Content cannot be empty')
        return v

class MemoryUpdateSchema(BaseModel):
    """Schema for updating a memory"""
    content: Optional[str] = Field(None, max_length=10000)
    summary: Optional[str] = Field(None, max_length=1000)
    importance: Optional[MemoryImportance] = None
    category: Optional[str] = Field(None, max_length=50)
    metadata: Optional[Dict[str, Any]] = None
    status: Optional[MemoryStatus] = None

class MemoryResponseSchema(BaseModel):
    """Schema for memory response"""
    id: str
    content: str
    summary: Optional[str]
    timestamp: datetime
    importance: MemoryImportance
    category: str
    metadata: Dict[str, Any]
    status: MemoryStatus
    vector_id: Optional[str]
    compression_score: Optional[float]
    related_memories: List[str] = Field(default_factory=list)

class MemoryListResponse(BaseModel):
    """Schema for list of memories response"""
    items: List[MemoryResponseSchema]
    total: int
    limit: int
    offset: int
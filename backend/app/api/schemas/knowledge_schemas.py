from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class NodeSchema(BaseModel):
    """Schema for knowledge graph node"""
    id: str = Field(..., min_length=1)
    label: str = Field(..., min_length=1)
    properties: Dict[str, Any] = Field(default_factory=dict)
    type: str = Field(default="entity")

class EdgeSchema(BaseModel):
    """Schema for knowledge graph edge"""
    id: str = Field(..., min_length=1)
    source: str = Field(..., min_length=1)
    target: str = Field(..., min_length=1)
    relation: str = Field(..., min_length=1)
    properties: Dict[str, Any] = Field(default_factory=dict)

class GraphSchema(BaseModel):
    """Schema for complete knowledge graph"""
    nodes: List[NodeSchema]
    edges: List[EdgeSchema]
    metadata: Dict[str, Any] = Field(default_factory=dict)
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class AgentState:
    """State for the LangGraph agent"""
    
    # Current message
    current_message: str = ""
    
    # Conversation history
    conversation_history: List[Dict[str, Any]] = field(default_factory=list)
    
    # Relevant memories
    relevant_memories: List[Dict[str, Any]] = field(default_factory=list)
    
    # Context
    context: Dict[str, Any] = field(default_factory=dict)
    
    # Processing results
    intent: str = ""
    entities: List[str] = field(default_factory=list)
    sentiment: str = ""
    confidence: float = 0.0
    
    # Response
    response: str = ""
    response_metadata: Dict[str, Any] = field(default_factory=dict)
    
    # Session info
    session_id: str = ""
    session_started: datetime = field(default_factory=datetime.now)
    
    # Error handling
    errors: List[str] = field(default_factory=list)
    is_complete: bool = False
    
    def add_message(self, role: str, content: str):
        """Add a message to the conversation history"""
        self.conversation_history.append({
            'role': role,
            'content': content,
            'timestamp': datetime.now().isoformat()
        })
    
    def add_memory(self, memory: Dict[str, Any]):
        """Add a memory to the context"""
        self.relevant_memories.append(memory)
    
    def update_context(self, key: str, value: Any):
        """Update context with a specific value"""
        self.context[key] = value
    
    def set_error(self, error: str):
        """Set an error state"""
        self.errors.append(error)
    
    def clear_errors(self):
        """Clear all errors"""
        self.errors.clear()
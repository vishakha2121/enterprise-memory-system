import re
from typing import Dict, Any, Optional
from datetime import datetime

def validate_memory_content(content: str) -> bool:
    """Validate memory content"""
    if not content:
        return False
    
    if len(content) > 10000:
        return False
    
    # Check for minimum word count
    words = content.split()
    if len(words) < 3:
        return False
    
    return True

def validate_memory_id(memory_id: str) -> bool:
    """Validate memory ID format"""
    # UUID format validation
    pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'
    return bool(re.match(pattern, memory_id))

def validate_importance_score(score: float) -> bool:
    """Validate importance score"""
    return 0.0 <= score <= 1.0

def validate_category(category: str) -> bool:
    """Validate category name"""
    if not category:
        return False
    return len(category) <= 50

def validate_timestamp(timestamp: datetime) -> bool:
    """Validate timestamp"""
    return timestamp <= datetime.now()

def validate_metadata(metadata: Dict[str, Any]) -> bool:
    """Validate metadata"""
    if not isinstance(metadata, dict):
        return False
    
    # Check size
    import sys
    if sys.getsizeof(metadata) > 1024 * 1024:  # 1MB limit
        return False
    
    return True

def sanitize_input(text: str) -> str:
    """Sanitize user input"""
    # Remove potential dangerous characters
    text = re.sub(r'[<>]', '', text)
    text = text.strip()
    return text
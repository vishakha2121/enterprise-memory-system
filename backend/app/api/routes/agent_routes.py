from fastapi import APIRouter, HTTPException, WebSocket
from typing import List, Dict, Any
import logging
from datetime import datetime

from ...services.agent_service import AgentService
from ...database.models import AgentMessage, AgentResponse

logger = logging.getLogger(__name__)
router = APIRouter()

agent_service = AgentService()

@router.post("/chat", response_model=AgentResponse)
async def chat_with_agent(
    message: str,
    session_id: str = None,
    context_memories: int = 5
):
    """Chat with the AI agent"""
    try:
        response = await agent_service.process_message(
            message,
            session_id,
            context_memories
        )
        return response
    except Exception as e:
        logger.error(f"Error processing agent message: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.post("/reset/{session_id}", response_model=Dict[str, Any])
async def reset_agent_session(session_id: str):
    """Reset agent session"""
    try:
        result = await agent_service.reset_session(session_id)
        return {"status": "success", "message": "Session reset successfully"}
    except Exception as e:
        logger.error(f"Error resetting session: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/status", response_model=Dict[str, Any])
async def get_agent_status():
    """Get agent status"""
    try:
        status = await agent_service.get_status()
        return status
    except Exception as e:
        logger.error(f"Error getting agent status: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/sessions", response_model=List[Dict[str, Any]])
async def get_active_sessions():
    """Get active agent sessions"""
    try:
        sessions = await agent_service.get_active_sessions()
        return sessions
    except Exception as e:
        logger.error(f"Error getting active sessions: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time agent communication"""
    await websocket.accept()
    session_id = None
    
    try:
        while True:
            data = await websocket.receive_json()
            
            # Handle connection initialization
            if data.get('type') == 'init':
                session_id = data.get('session_id', str(datetime.now().timestamp()))
                await websocket.send_json({
                    'type': 'connected',
                    'session_id': session_id,
                    'status': 'ready'
                })
                continue
            
            # Process message
            if data.get('type') == 'message':
                message = data.get('content', '')
                if not message:
                    await websocket.send_json({
                        'type': 'error',
                        'message': 'Empty message'
                    })
                    continue
                
                # Process message
                response = await agent_service.process_message(
                    message,
                    session_id or str(datetime.now().timestamp()),
                    data.get('context_memories', 5)
                )
                
                # Send response
                await websocket.send_json({
                    'type': 'response',
                    'content': response.message,
                    'confidence': response.confidence,
                    'related_memories': response.related_memories,
                    'timestamp': response.timestamp.isoformat()
                })
    
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        await websocket.close(code=4000, reason=str(e))
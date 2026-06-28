from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
import logging
from contextlib import asynccontextmanager

from .config import settings
from .api.routes import (
    memory_routes,
    knowledge_routes,
    compression_routes,
    agent_routes
)
from .database.neo4j_connection import neo4j_manager
from .database.chromadb_connection import chromadb_manager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/app.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup/shutdown events"""
    # Startup
    logger.info("Starting AI Memory OS Backend...")
    try:
        # Initialize database connections
        await neo4j_manager.connect()
        await chromadb_manager.connect()
        logger.info("Database connections established successfully")
    except Exception as e:
        logger.error(f"Failed to connect to databases: {e}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down AI Memory OS Backend...")
    await neo4j_manager.disconnect()
    await chromadb_manager.disconnect()
    logger.info("Database connections closed")

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI Enterprise Memory Operating System - Long-term memory platform for enterprise AI assistants",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add trusted host middleware
app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["*"]  # Configure as needed for production
)

# Include routers
app.include_router(memory_routes.router, prefix="/api/v1/memories", tags=["memories"])
app.include_router(knowledge_routes.router, prefix="/api/v1/knowledge", tags=["knowledge"])
app.include_router(compression_routes.router, prefix="/api/v1/compression", tags=["compression"])
app.include_router(agent_routes.router, prefix="/api/v1/agent", tags=["agent"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Enterprise Memory Operating System",
        "version": settings.APP_VERSION,
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "services": {
            "neo4j": neo4j_manager.is_connected(),
            "chromadb": chromadb_manager.is_connected()
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
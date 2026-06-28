from neo4j import AsyncGraphDatabase, AsyncDriver
import logging
from typing import Optional, Dict, Any, List
from ..config import settings

logger = logging.getLogger(__name__)

class Neo4jManager:
    """Neo4j database connection manager"""
    
    def __init__(self):
        self.driver: Optional[AsyncDriver] = None
        self._connected = False
    
    async def connect(self) -> None:
        """Establish connection to Neo4j"""
        try:
            self.driver = AsyncGraphDatabase.driver(
                settings.NEO4J_URI,
                auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
            )
            await self.driver.verify_connectivity()
            self._connected = True
            logger.info("Connected to Neo4j database")
            
            # Initialize graph schema
            await self._init_schema()
        except Exception as e:
            logger.error(f"Failed to connect to Neo4j: {e}")
            raise
    
    async def disconnect(self) -> None:
        """Close connection to Neo4j"""
        if self.driver:
            await self.driver.close()
            self._connected = False
            logger.info("Disconnected from Neo4j")
    
    async def _init_schema(self) -> None:
        """Initialize database schema and constraints"""
        queries = [
            "CREATE CONSTRAINT IF NOT EXISTS FOR (m:Memory) REQUIRE m.id IS UNIQUE",
            "CREATE CONSTRAINT IF NOT EXISTS FOR (e:Entity) REQUIRE e.id IS UNIQUE",
            "CREATE CONSTRAINT IF NOT EXISTS FOR (c:Concept) REQUIRE c.id IS UNIQUE",
            "CREATE INDEX IF NOT EXISTS FOR (m:Memory) ON (m.timestamp)",
            "CREATE INDEX IF NOT EXISTS FOR (m:Memory) ON (m.importance)"
        ]
        
        async with self.driver.session() as session:
            for query in queries:
                await session.run(query)
        logger.info("Neo4j schema initialized")
    
    def is_connected(self) -> bool:
        """Check if connected to Neo4j"""
        return self._connected and self.driver is not None
    
    async def execute_query(self, query: str, parameters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Execute a Cypher query and return results"""
        if not self.is_connected():
            raise ConnectionError("Not connected to Neo4j")
        
        async with self.driver.session() as session:
            result = await session.run(query, parameters or {})
            return [record.data() for record in result]
    
    async def create_memory_node(self, memory_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a memory node in the knowledge graph"""
        query = """
        CREATE (m:Memory {
            id: $id,
            content: $content,
            summary: $summary,
            timestamp: $timestamp,
            importance: $importance,
            category: $category,
            metadata: $metadata
        })
        RETURN m
        """
        result = await self.execute_query(query, memory_data)
        return result[0]['m'] if result else None
    
    async def create_relationship(self, from_id: str, to_id: str, rel_type: str, properties: Dict[str, Any] = None):
        """Create a relationship between two nodes"""
        query = f"""
        MATCH (a {{id: $from_id}})
        MATCH (b {{id: $to_id}})
        CREATE (a)-[r:{rel_type} $properties]->(b)
        RETURN r
        """
        params = {
            "from_id": from_id,
            "to_id": to_id,
            "properties": properties or {}
        }
        return await self.execute_query(query, params)
    
    async def get_related_memories(self, memory_id: str, depth: int = 2) -> List[Dict[str, Any]]:
        """Get related memories from the knowledge graph"""
        query = """
        MATCH (m:Memory {id: $memory_id})
        CALL gds.bfs.stream('Memory', {
            sourceNode: id(m),
            maxDepth: $depth
        })
        YIELD nodeIds
        UNWIND nodeIds AS nodeId
        MATCH (n) WHERE id(n) = nodeId
        RETURN n
        """
        result = await self.execute_query(query, {"memory_id": memory_id, "depth": depth})
        return [record['n'] for record in result]

# Singleton instance
neo4j_manager = Neo4jManager()
import uuid
from typing import List, Dict, Any, Optional
import logging
import re
from collections import defaultdict

from ..database.models import KnowledgeNode, KnowledgeEdge, MemoryGraph
from ..database.neo4j_connection import neo4j_manager
from ..utils.text_processor import TextProcessor
from ..utils.gemini_helper import GeminiHelper

logger = logging.getLogger(__name__)

class KnowledgeService:
    """Service for managing knowledge graph operations"""
    
    def __init__(self):
        self.text_processor = TextProcessor()
        self.gemini_helper = GeminiHelper()
    
    async def create_node(self, node: KnowledgeNode) -> KnowledgeNode:
        """Create a knowledge graph node"""
        try:
            # Generate ID if not provided
            if not node.id:
                node.id = str(uuid.uuid4())
            
            # Create node in Neo4j
            query = """
            CREATE (n:Node {
                id: $id,
                label: $label,
                type: $type,
                properties: $properties,
                created_at: datetime()
            })
            RETURN n
            """
            
            result = await neo4j_manager.execute_query(
                query,
                {
                    "id": node.id,
                    "label": node.label,
                    "type": node.type,
                    "properties": node.properties
                }
            )
            
            if result:
                return KnowledgeNode(**result[0]['n'])
            
            raise Exception("Failed to create node")
            
        except Exception as e:
            logger.error(f"Error creating knowledge node: {e}")
            raise
    
    async def create_edge(self, edge: KnowledgeEdge) -> KnowledgeEdge:
        """Create a knowledge graph edge"""
        try:
            # Generate ID if not provided
            if not edge.id:
                edge.id = str(uuid.uuid4())
            
            # Create edge in Neo4j
            query = """
            MATCH (a {id: $source})
            MATCH (b {id: $target})
            CREATE (a)-[r:RELATES_TO {
                id: $id,
                relation: $relation,
                properties: $properties,
                created_at: datetime()
            }]->(b)
            RETURN r
            """
            
            result = await neo4j_manager.execute_query(
                query,
                {
                    "id": edge.id,
                    "source": edge.source,
                    "target": edge.target,
                    "relation": edge.relation,
                    "properties": edge.properties
                }
            )
            
            if result:
                return KnowledgeEdge(**result[0]['r'])
            
            raise Exception("Failed to create edge")
            
        except Exception as e:
            logger.error(f"Error creating knowledge edge: {e}")
            raise
    
    async def get_graph(self, memory_id: str, depth: int = 2) -> Optional[MemoryGraph]:
        """Get knowledge graph for a memory"""
        try:
            # Get memory
            query = "MATCH (m:Memory {id: $id}) RETURN m"
            memory_result = await neo4j_manager.execute_query(query, {"id": memory_id})
            
            if not memory_result:
                return None
            
            # Get related nodes and edges
            graph_query = """
            MATCH (m:Memory {id: $id})
            OPTIONAL MATCH (m)-[r:RELATES_TO*1..$depth]-(n)
            RETURN m, collect(DISTINCT n) as nodes, collect(DISTINCT r) as edges
            """
            
            result = await neo4j_manager.execute_query(
                graph_query,
                {"id": memory_id, "depth": depth}
            )
            
            if not result:
                return None
            
            data = result[0]
            
            # Format nodes
            nodes = []
            node_ids = set()
            
            # Add main memory as node
            main_node = KnowledgeNode(
                id=memory_id,
                label="Memory",
                properties=data['m'],
                type="memory"
            )
            nodes.append(main_node)
            node_ids.add(memory_id)
            
            # Add related nodes
            for node in data.get('nodes', []):
                if node and node['id'] not in node_ids:
                    node_type = node.get('type', 'entity')
                    node_label = node.get('label', 'Unknown')
                    nodes.append(
                        KnowledgeNode(
                            id=node['id'],
                            label=node_label,
                            properties=node,
                            type=node_type
                        )
                    )
                    node_ids.add(node['id'])
            
            # Format edges
            edges = []
            for edge in data.get('edges', []):
                if edge:
                    edges.append(
                        KnowledgeEdge(
                            id=edge['id'],
                            source=edge['source'],
                            target=edge['target'],
                            relation=edge['relation'],
                            properties=edge.get('properties', {})
                        )
                    )
            
            return MemoryGraph(
                nodes=nodes,
                edges=edges,
                metadata={
                    "total_nodes": len(nodes),
                    "total_edges": len(edges),
                    "depth": depth
                }
            )
            
        except Exception as e:
            logger.error(f"Error getting knowledge graph: {e}")
            raise
    
    async def get_node(self, node_id: str) -> Optional[KnowledgeNode]:
        """Get a specific knowledge node"""
        try:
            query = "MATCH (n {id: $id}) RETURN n"
            result = await neo4j_manager.execute_query(query, {"id": node_id})
            
            if not result:
                return None
            
            return KnowledgeNode(**result[0]['n'])
            
        except Exception as e:
            logger.error(f"Error getting node {node_id}: {e}")
            raise
    
    async def search(self, query: str, node_type: str = None, limit: int = 20) -> List[Dict[str, Any]]:
        """Search knowledge graph"""
        try:
            search_query = """
            MATCH (n)
            WHERE n.id CONTAINS $query OR n.label CONTAINS $query OR n.content CONTAINS $query
            """
            
            if node_type:
                search_query += " AND n.type = $node_type"
            
            search_query += " RETURN n LIMIT $limit"
            
            params = {"query": query, "limit": limit}
            if node_type:
                params["node_type"] = node_type
            
            result = await neo4j_manager.execute_query(search_query, params)
            
            return [{"node": record['n']} for record in result]
            
        except Exception as e:
            logger.error(f"Error searching knowledge: {e}")
            raise
    
    async def extract_from_text(self, text: str) -> List[KnowledgeNode]:
        """Extract knowledge from text content"""
        try:
            # Process text
            processed_text = self.text_processor.process(text)
            
            # Use Gemini to extract entities and relationships
            prompt = f"""
            Extract entities and relationships from the following text:
            
            {processed_text}
            
            Return a JSON object with:
            1. entities: List of entities with their type (person, organization, concept, etc.)
            2. relationships: List of relationships between entities
            
            Format:
            {{
                "entities": [
                    {{"id": "e1", "label": "Entity Name", "type": "person"}}
                ],
                "relationships": [
                    {{"source": "e1", "target": "e2", "relation": "works_with"}}
                ]
            }}
            """
            
            response = await self.gemini_helper.generate_content(prompt)
            
            # Parse response and create nodes
            extracted_data = self._parse_extracted_data(response)
            
            # Create nodes
            nodes = []
            for entity in extracted_data.get('entities', []):
                node = KnowledgeNode(
                    id=entity.get('id', str(uuid.uuid4())),
                    label=entity.get('label', 'Unknown'),
                    properties=entity,
                    type=entity.get('type', 'entity')
                )
                nodes.append(node)
                
                # Create node in database
                await self.create_node(node)
            
            # Create edges
            for relationship in extracted_data.get('relationships', []):
                edge = KnowledgeEdge(
                    id=str(uuid.uuid4()),
                    source=relationship.get('source'),
                    target=relationship.get('target'),
                    relation=relationship.get('relation', 'related_to')
                )
                await self.create_edge(edge)
            
            return nodes
            
        except Exception as e:
            logger.error(f"Error extracting knowledge: {e}")
            raise
    
    def _parse_extracted_data(self, response: str) -> Dict[str, Any]:
        """Parse extracted data from Gemini response"""
        try:
            # Try to parse as JSON
            import json
            # Find JSON in response
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            return {"entities": [], "relationships": []}
        except:
            return {"entities": [], "relationships": []}
    
    async def delete_node(self, node_id: str) -> bool:
        """Delete a knowledge node"""
        try:
            query = "MATCH (n {id: $id}) DETACH DELETE n"
            await neo4j_manager.execute_query(query, {"id": node_id})
            return True
            
        except Exception as e:
            logger.error(f"Error deleting node {node_id}: {e}")
            raise
    
    async def get_stats(self) -> Dict[str, Any]:
        """Get knowledge graph statistics"""
        try:
            # Count nodes
            node_query = "MATCH (n) RETURN count(n) as count"
            node_result = await neo4j_manager.execute_query(node_query)
            
            # Count edges
            edge_query = "MATCH ()-[r]->() RETURN count(r) as count"
            edge_result = await neo4j_manager.execute_query(edge_query)
            
            # Get node type distribution
            type_query = """
            MATCH (n)
            RETURN n.type as type, count(*) as count
            GROUP BY n.type
            """
            type_result = await neo4j_manager.execute_query(type_query)
            
            return {
                "total_nodes": node_result[0]['count'] if node_result else 0,
                "total_edges": edge_result[0]['count'] if edge_result else 0,
                "node_types": [{"type": r['type'], "count": r['count']} for r in type_result]
            }
            
        except Exception as e:
            logger.error(f"Error getting knowledge stats: {e}")
            raise
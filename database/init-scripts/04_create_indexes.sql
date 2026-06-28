-- Create additional indexes for performance
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_memories_created_at_desc ON memories(created_at DESC);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_memories_importance_created ON memories(importance, created_at DESC);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_memories_category_created ON memories(category, created_at DESC);

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_knowledge_nodes_label_trgm ON knowledge_nodes USING gin(label gin_trgm_ops);
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_knowledge_edges_source_target ON knowledge_edges(source_id, target_id);

-- Create function for updating updated_at
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Create triggers for updated_at
CREATE TRIGGER update_memories_updated_at 
    BEFORE UPDATE ON memories 
    FOR EACH ROW 
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_users_updated_at 
    BEFORE UPDATE ON users 
    FOR EACH ROW 
    EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_agent_sessions_updated_at 
    BEFORE UPDATE ON agent_sessions 
    FOR EACH ROW 
    EXECUTE FUNCTION update_updated_at_column();
-- Add compression related tables
CREATE TABLE IF NOT EXISTS compression_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    memory_ids UUID[],
    original_count INTEGER,
    compressed_count INTEGER,
    compression_ratio FLOAT,
    method VARCHAR(50),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS forgetting_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    memory_ids UUID[],
    reason VARCHAR(255),
    threshold_days INTEGER,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO migrations (version) VALUES ('002_add_compression_tables');
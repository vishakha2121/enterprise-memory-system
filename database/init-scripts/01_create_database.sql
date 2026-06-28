-- Create database
CREATE DATABASE IF NOT EXISTS ai_memory_os;
\c ai_memory_os;

-- Create extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";
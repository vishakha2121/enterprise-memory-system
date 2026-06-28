#!/bin/bash

echo "🚀 Setting up AI Memory OS..."

# Create directories
mkdir -p backend/data/chromadb
mkdir -p backend/logs
mkdir -p database/backups

# Install dependencies
echo "📦 Installing Python dependencies..."
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd ..

echo "📦 Installing Node dependencies..."
cd frontend
npm install
cd ..

# Set up environment files
echo "🔧 Setting up environment files..."
cp backend/.env.example backend/.env 2>/dev/null || true
cp frontend/.env.example frontend/.env 2>/dev/null || true

# Start databases
echo "🗄️ Starting databases..."
cd database
docker-compose -f docker-compose.db.yml up -d
cd ..

echo "✅ Setup complete!"
echo "Start the backend: cd backend && uvicorn app.main:app --reload"
echo "Start the frontend: cd frontend && npm start"
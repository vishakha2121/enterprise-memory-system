#!/bin/bash

echo "🚀 Starting AI Memory OS in development mode..."

# Start databases
echo "🗄️ Starting databases..."
docker-compose -f docker-compose.yml up -d

# Start backend
echo "⚡ Starting backend..."
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
cd ..

# Start frontend
echo "🎨 Starting frontend..."
cd frontend
npm start &
FRONTEND_PID=$!
cd ..

echo "✅ All services started!"
echo "📊 Backend: http://localhost:8000"
echo "🎨 Frontend: http://localhost:3000"
echo "🗄️ Neo4j: http://localhost:7474"
echo "🐘 PostgreSQL: localhost:5432"

# Wait for user input to stop
read -p "Press any key to stop services..."

# Clean up
echo "🛑 Stopping services..."
kill $BACKEND_PID $FRONTEND_PID
docker-compose down
echo "✅ Services stopped."
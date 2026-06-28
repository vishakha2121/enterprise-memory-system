#!/bin/bash

echo "🧪 Testing API endpoints..."

BASE_URL="http://localhost:8000/api/v1"

# Health check
echo "Testing health endpoint..."
curl -s $BASE_URL/../health | jq .

# Create a memory
echo "Creating a test memory..."
MEMORY_ID=$(curl -s -X POST $BASE_URL/memories \
  -H "Content-Type: application/json" \
  -d '{"content":"Test memory for API testing","importance":"medium","category":"test"}' \
  | jq -r '.id')

echo "Created memory: $MEMORY_ID"

# Get the memory
echo "Fetching the memory..."
curl -s $BASE_URL/memories/$MEMORY_ID | jq .

# Search
echo "Searching for memories..."
curl -s "$BASE_URL/memories?search=test" | jq .

# Delete the memory
echo "Deleting the memory..."
curl -s -X DELETE $BASE_URL/memories/$MEMORY_ID

echo "✅ API testing complete!"
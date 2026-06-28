#!/usr/bin/env python3
import requests
import json
import random

BASE_URL = "http://localhost:8000/api/v1"

def seed_memories():
    """Seed sample memories"""
    sample_memories = [
        "The AI Memory OS stores information in a knowledge graph.",
        "Memory compression helps reduce storage requirements.",
        "The AI agent can answer questions using stored memories.",
        "Knowledge graphs show relationships between memories.",
        "Vector embeddings enable semantic search.",
        "LangGraph orchestrates agent workflows.",
        "Gemini API powers the natural language understanding.",
        "Memories can be categorized and prioritized.",
        "Forgetting old memories helps maintain relevance.",
        "The dashboard provides system overview and statistics."
    ]
    
    for content in sample_memories:
        response = requests.post(
            f"{BASE_URL}/memories",
            json={
                "content": content,
                "importance": random.choice(["low", "medium", "high"]),
                "category": random.choice(["general", "work", "personal"]),
                "metadata": {"source": "seed_data"}
            }
        )
        if response.status_code == 201:
            print(f"✅ Created memory: {content[:50]}...")
        else:
            print(f"❌ Failed to create memory: {response.status_code}")

if __name__ == "__main__":
    print("🌱 Seeding sample data...")
    seed_memories()
    print("✅ Seeding complete!")
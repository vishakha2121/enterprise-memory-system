
# Deployment Guide - AI Memory OS

## Prerequisites
- Docker and Docker Compose
- Node.js 18+
- Python 3.10+
- PostgreSQL 15+
- Neo4j 5+

## Local Development

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
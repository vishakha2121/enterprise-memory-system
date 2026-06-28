# API Documentation - AI Memory OS

## Base URL
`http://localhost:8000/api/v1`

## Authentication
Currently in development. Future versions will use JWT tokens.

## Endpoints

### Memories

#### GET /memories
Get all memories with pagination.

**Parameters:**
- `limit` (query, optional): Number of results (default: 100)
- `offset` (query, optional): Pagination offset (default: 0)
- `category` (query, optional): Filter by category
- `importance` (query, optional): Filter by importance

**Response:**
```json
{
  "items": [...],
  "total": 100,
  "limit": 10,
  "offset": 0
}
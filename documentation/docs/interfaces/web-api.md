# Web API

AstralMath provides a RESTful API built with FastAPI for web and mobile applications.

## Quick Start

### Start the Server

```bash
# Development mode
uv run uvicorn astralmath.web:app --host 0.0.0.0 --port 8000 --reload

# Or using make
make backend
```

### Base URL

```
http://localhost:8000
```

### API Documentation

Interactive documentation is available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints

### Health Check

Check if the service is running:

```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "version": "0.1.0"
}
```

### Generate Birth Chart

Create a Vedic birth chart:

```http
POST /chart
Content-Type: application/json
```

**Request Body:**
```json
{
  "year": 1990,
  "month": 5,
  "day": 15,
  "hour": 14,
  "minute": 30,
  "latitude": 28.6139,
  "longitude": 77.2090,
  "timezone": "Asia/Kolkata"
}
```

**Response:**
```json
{
  "ascendant": 156.75,
  "planets": {
    "SU": {
      "name": "SU",
      "longitude": 54.25,
      "sign": 2,
      "house": 9,
      "nakshatra": "Rohini",
      "nakshatra_pada": 2
    },
    "MO": {
      "name": "MO",
      "longitude": 123.45,
      "sign": 5,
      "house": 12,
      "nakshatra": "Magha",
      "nakshatra_pada": 1
    }
  },
  "houses": [
    {"number": 1, "longitude": 156.75, "sign": 6},
    {"number": 2, "longitude": 186.75, "sign": 7}
  ],
  "aspects": [...],
  "dashas": [
    {
      "planet": "VE",
      "start_date": "1990-05-15",
      "end_date": "2010-05-15"
    }
  ],
  "yogas": [
    {
      "name": "Gajakesari Yoga",
      "type": "raja",
      "description": "Jupiter in kendra from Moon"
    }
  ],
  "vimshottari_dasha": {
    "current_mahadasha": "VE",
    "current_antardasha": "SA",
    "remaining_years": 5.5
  }
}
```

### Calculate Compatibility

Analyze relationship compatibility:

```http
POST /compatibility
Content-Type: application/json
```

**Request Body:**
```json
{
  "person1": {
    "year": 1990,
    "month": 5,
    "day": 15,
    "hour": 14,
    "minute": 30,
    "latitude": 28.6139,
    "longitude": 77.2090,
    "timezone": "Asia/Kolkata"
  },
  "person2": {
    "year": 1988,
    "month": 8,
    "day": 22,
    "hour": 9,
    "minute": 45,
    "latitude": 19.0760,
    "longitude": 72.8777,
    "timezone": "Asia/Kolkata"
  }
}
```

**Response:**
```json
{
  "total_score": 28,
  "max_score": 36,
  "percentage": 77.8,
  "detailed_scores": {
    "varna": 1,
    "vashya": 2,
    "tara": 3,
    "yoni": 3,
    "graha_maitri": 4,
    "gana": 6,
    "bhakoot": 7,
    "nadi": 2
  },
  "recommendation": "Good compatibility"
}
```

### Get Chart Interpretation

Get AI-powered chart interpretation:

```http
POST /chart/interpretation
Content-Type: application/json
```

**Request Body:**
```json
{
  "year": 1990,
  "month": 5,
  "day": 15,
  "hour": 14,
  "minute": 30,
  "latitude": 28.6139,
  "longitude": 77.2090,
  "timezone": "Asia/Kolkata"
}
```

**Response:**
```json
{
  "summary": "A balanced chart with strong...",
  "personality": "Your Virgo ascendant indicates...",
  "career": "With the 10th house lord...",
  "relationships": "Venus in the 9th house..."
}
```

!!! note
    AI interpretation requires `OPENAI_API_KEY` environment variable.

### Get Planet Details

Get detailed information about planets:

```http
POST /planets/detail
Content-Type: application/json
```

**Request Body:**
```json
{
  "year": 1990,
  "month": 5,
  "day": 15,
  "hour": 14,
  "minute": 30,
  "latitude": 28.6139,
  "longitude": 77.2090,
  "timezone": "Asia/Kolkata"
}
```

## Error Responses

### Validation Error (422)

```json
{
  "detail": [
    {
      "loc": ["body", "year"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

### Server Error (500)

```json
{
  "detail": "Ephemeris calculation failed"
}
```

## Code Examples

### Python (requests)

```python
import requests

url = "http://localhost:8000/chart"
data = {
    "year": 1990, "month": 5, "day": 15,
    "hour": 14, "minute": 30,
    "latitude": 28.6139, "longitude": 77.2090,
    "timezone": "Asia/Kolkata"
}

response = requests.post(url, json=data)
chart = response.json()

print(f"Ascendant: {chart['ascendant']}")
print(f"Sun Sign: {chart['planets']['SU']['sign']}")
```

### JavaScript (fetch)

```javascript
const response = await fetch('http://localhost:8000/chart', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    year: 1990, month: 5, day: 15,
    hour: 14, minute: 30,
    latitude: 28.6139, longitude: 77.2090,
    timezone: 'Asia/Kolkata'
  })
});

const chart = await response.json();
console.log('Ascendant:', chart.ascendant);
```

### cURL

```bash
curl -X POST http://localhost:8000/chart \
  -H "Content-Type: application/json" \
  -d '{
    "year": 1990, "month": 5, "day": 15,
    "hour": 14, "minute": 30,
    "latitude": 28.6139, "longitude": 77.2090,
    "timezone": "Asia/Kolkata"
  }'
```

## CORS Configuration

The API allows cross-origin requests for local development. For production, configure allowed origins in the application.

## Rate Limiting

No rate limiting is applied by default. For production, consider adding rate limiting middleware.

## Authentication

No authentication is required by default. For production deployments, implement appropriate authentication.

## Production Deployment

### Using Gunicorn

```bash
uv run gunicorn astralmath.web:app \
  -w 4 \
  -k uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

### Environment Variables

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | For AI interpretations |
| `ASTRONOMY_API_KEY` | For real-time data |

## Next Steps

- [Python Library](python-library.md) - Direct Python integration
- [CLI Commands](cli.md) - Command-line interface
- [Web UI](web-ui.md) - Browser interface

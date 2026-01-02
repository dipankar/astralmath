# Configuration

Configure AstroGuide for your needs.

## Environment Variables

AstroGuide uses environment variables for optional features. Create a `.env` file in the project root:

```bash
# .env
OPENAI_API_KEY=sk-your-openai-key-here
ASTRONOMY_API_KEY=your-astronomy-api-key
```

### Available Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key for AI interpretations | None |
| `ASTRONOMY_API_KEY` | Real-time astronomy data API key | None |

## AI Interpretations

To enable AI-powered chart interpretations, you need an OpenAI API key:

1. Sign up at [OpenAI](https://platform.openai.com/)
2. Generate an API key
3. Add to your `.env` file:

```bash
OPENAI_API_KEY=sk-your-key-here
```

### Using AI Interpretations

```python
from astroguide import VedicChart, interpret_chart

chart = VedicChart(birth_time, lat, lon, timezone)

# Generate AI interpretation
interpretation = interpret_chart(chart)
print(interpretation)
```

## Ayanamsa Settings

AstroGuide uses the Lahiri ayanamsa by default. This is configured in the core library and follows traditional Vedic astrology standards.

## Web API Configuration

### CORS Settings

The Web API allows cross-origin requests by default for local development. For production, configure allowed origins in `astroguide/web.py`.

### Port Configuration

Default ports:
- **Backend API**: 8000
- **Frontend UI**: 5173

Change the backend port:
```bash
uv run uvicorn astroguide.web:app --port 9000
```

Change the frontend port:
```bash
cd astroguide-ui
npm run dev -- --port 3000
```

## Development Configuration

### Using the Makefile

The Makefile provides convenient commands:

```bash
# See all options
make help

# Run in development mode
make dev

# Run tests
make test

# Format code
make format
```

### Testing Configuration

Test settings are in `pytest.ini`:

```ini
[pytest]
asyncio_mode = auto
```

Run tests with coverage:
```bash
uv run pytest --cov=astroguide
```

## Production Configuration

### Running in Production

For production deployments:

```bash
# Use production-grade server
make backend-prod

# Or manually with gunicorn
uv run gunicorn astroguide.web:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Building the Frontend

```bash
cd astroguide-ui
npm run build
npm run preview  # Test production build
```

## Troubleshooting

### Environment Variables Not Loading

Ensure you have `python-dotenv` installed and your `.env` file is in the project root:

```bash
# Check if .env exists
ls -la .env

# Verify dotenv is installed
uv pip show python-dotenv
```

### API Key Issues

Test your API key:

```python
import os
from dotenv import load_dotenv

load_dotenv()
print(f"API Key loaded: {bool(os.getenv('OPENAI_API_KEY'))}")
```

## Next Steps

- [CLI Commands](../interfaces/cli.md) - Use the command-line interface
- [Web API](../interfaces/web-api.md) - Build applications with the API
- [Python Library](../interfaces/python-library.md) - Integrate into Python projects

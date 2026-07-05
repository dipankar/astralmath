# Installation

This guide covers installing AstralMath on your system.

## Requirements

- **Python**: 3.11 or higher
- **Node.js**: 16+ (only required for Web UI)
- **Operating System**: Linux, macOS, or Windows

## Quick Install

The fastest way to install AstralMath with all dependencies:

```bash
# Clone the repository
git clone https://github.com/yourusername/astralmath.git
cd astralmath

# Install everything (backend + frontend)
make install
```

## Backend Installation

### Using uv (Recommended)

[uv](https://github.com/astral-sh/uv) is a fast Python package manager:

```bash
# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install AstralMath dependencies
uv sync
```

### Using pip

```bash
# Create a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -e .
```

## Frontend Installation (Optional)

The Web UI requires Node.js:

```bash
cd astralmath-ui
npm install
```

## Verifying Installation

### Check CLI

```bash
astralmath --version
```

Expected output:
```
AstralMath v0.1.0
```

### Check Python Library

```python
from astralmath import VedicChart
print("AstralMath installed successfully!")
```

### Check Web API

```bash
# Start the server
uv run uvicorn astralmath.web:app --port 8000

# In another terminal, check health
curl http://localhost:8000/health
```

## Environment Variables

AstralMath uses optional environment variables for additional features:

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | Enable AI-powered interpretations | No |
| `ASTRONOMY_API_KEY` | Enable real-time planetary data | No |

Create a `.env` file in the project root:

```bash
# .env
OPENAI_API_KEY=your_openai_api_key_here
ASTRONOMY_API_KEY=your_astronomy_api_key_here
```

## Troubleshooting

### Swiss Ephemeris Issues

If you encounter Swiss Ephemeris errors:

```bash
# Ensure pyswisseph is installed correctly
uv pip install --force-reinstall pyswisseph
```

### Permission Errors on Linux

```bash
# Ensure proper permissions
chmod +x $(which astralmath)
```

### Node.js Version Issues

```bash
# Check your Node.js version
node --version

# Use nvm to install correct version
nvm install 18
nvm use 18
```

## Next Steps

Now that AstralMath is installed:

1. [Quick Start Guide](quickstart.md) - Generate your first chart
2. [Configuration](configuration.md) - Set up API keys
3. [CLI Commands](../interfaces/cli.md) - Learn command-line usage

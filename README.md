# AstralMath

### Astrology, solved by mathematics.

The open-source, astronomy-driven engine for astrology — accurate birth-chart calculations, interpretations, and multiple interfaces (Python library, CLI, Web API, Web UI), all built on Swiss Ephemeris.

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Website](https://img.shields.io/badge/web-astralmath.com-8b7bff.svg)](https://www.astralmath.com)

> This is the Python engine behind **[astralmath.com](https://www.astralmath.com)** — where the same Swiss Ephemeris calculations run in your browser via WebAssembly. Astronomy is exact; interpretation is a labelled tradition, never dressed up as prediction.

## Features

- **Precise Calculations**: Swiss Ephemeris for astronomical accuracy
- **Complete System**: Planets, houses, nakshatras, aspects, dashas, yogas
- **Multiple Interfaces**: Python library, CLI, Web API, Web UI
- **AI Integration**: OpenAI-powered chart interpretations
- **Vedic Tradition**: Authentic calculations with modern technology

## Quick Start

### Installation

```bash
# Install all dependencies (backend + frontend)
make install

# Or install separately:
uv sync              # Backend only
cd astralmath-ui && npm install  # Frontend only
```

### Basic Usage

```python
from astralmath import VedicChart
from datetime import datetime
import pytz

# Generate a birth chart
birth_time = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
chart = VedicChart(birth_time, 28.6139, 77.2090, 'Asia/Kolkata')

# Access chart information
print(f"Ascendant: {chart.ascendant:.2f}°")
print(f"Sun in {chart.planets['SU'].sign} sign")
print(f"Moon in {chart.planets['MO'].nakshatra.name} nakshatra")
```

### Command Line

```bash
# Generate a chart
astralmath chart --year 1990 --month 5 --day 15 --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata

# Show planetary positions
astralmath planets --year 1990 --month 5 --day 15 --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata
```

### Web API

```bash
# Start the API server
uv run uvicorn astralmath.web:app --host 0.0.0.0 --port 8000

# API documentation available at: http://localhost:8000/docs
```

### Web Interface

```bash
# Start the web UI
cd astralmath-ui
npm install
npm run dev

# Access at: http://localhost:5173
```

## Development

### Quick Development with Makefile

AstralMath includes a comprehensive Makefile for easy development:

```bash
# See all available commands
make help

# Run both backend and frontend together
make dev

# Run backend only (port 8000)
make backend

# Run frontend only (port 5173)
make frontend

# Run with tmux (split panes)
make dev-tmux

# Run tests
make test
make test-coverage

# Code quality
make lint
make format
make clean

# Production builds
make build-frontend
make backend-prod
```

**Available URLs:**
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Frontend UI: http://localhost:5173

## Architecture

```
┌─────────────────────────────────────────────────┐
│              Web UI (Vue 3 + Tailwind)          │
├─────────────────────────────────────────────────┤
│          Web API (FastAPI + Services)           │
├─────────────────────────────────────────────────┤
│               CLI Application                   │
├─────────────────────────────────────────────────┤
│       Core Library (Python + ChartBuilder)      │
├─────────────────────────────────────────────────┤
│            Swiss Ephemeris (C Library)          │
└─────────────────────────────────────────────────┘
```

### Layered Architecture

- **Data Layer**: Zodiac, nakshatra, and planet constant definitions
- **Calculation Layer**: Pure calculation functions (dashas, strength, transits)
- **Domain Layer**: Chart, Planet, and House models with behavior
- **Service Layer**: Business logic and response formatting
- **API Layer**: FastAPI endpoints with validation
- **UI Layer**: Vue 3 Composition API with Tailwind CSS

## Supported Calculations

### Core Features
- **Planetary Positions**: Sidereal coordinates for all 9 planets
- **House System**: Placidus house calculations
- **Nakshatras**: 27 lunar mansions with pada divisions
- **Aspects**: Traditional and modern aspect calculations
- **Dashas**: Vimshottari dasha system with sub-periods

### Advanced Features
- **Yogas**: Raja, Dhana, and other planetary combinations
- **Shadbala**: Six-fold planetary strength analysis
- **Ashtakavarga**: Benefic point system for all planets
- **Jaimini**: Alternative calculation system
- **Compatibility**: Guna Milan for relationship analysis

### AI Integration
- **OpenAI**: Natural language chart interpretations
- **Contextual**: Explanations tailored to individual charts
- **Educational**: Learn astrology through AI explanations

## Documentation

Comprehensive documentation is available in the [`docs/`](docs/) directory:

- **[Complete Documentation](docs/README.md)** - Start here for full documentation
- **[API Reference](docs/API_REFERENCE.md)** - Function and endpoint documentation
- **[Astrology Calculations](docs/ASTROLOGY_CALCULATIONS.md)** - Detailed calculation methods
- **[Architecture Guide](docs/ARCHITECTURE.md)** - System design and components

### Component Documentation
- **[CLI Guide](docs/CLI_SUMMARY.md)** - Command-line interface usage
- **[Web API Guide](docs/WEB_SERVICE_SUMMARY.md)** - REST API documentation
- **[Web UI Guide](docs/UI_SUMMARY.md)** - Web interface features

## Requirements

- **Python**: 3.11 or higher
- **Node.js**: 16+ (for web UI)
- **Dependencies**: Swiss Ephemeris, FastAPI, Vue 3

## Development

```bash
# Clone the repository
git clone https://github.com/Skelf-Research/astralmath.git
cd astralmath

# Install dependencies
uv sync --all-extras

# Run tests
uv run pytest

# Start development server
uv run uvicorn astralmath.web:app --reload
```

## Examples

### Chart Analysis
```python
# Generate detailed chart analysis
from astralmath import VedicChart, interpret_chart

chart = VedicChart(birth_time, latitude, longitude, timezone)
interpretation = interpret_chart(chart)

# Print yogas
for yoga in chart.yogas:
    print(f"{yoga.name}: {yoga.description}")

# Print current dasha
current_dasha = chart.vimshottari_dasha
print(f"Current period: {current_dasha['current_mahadasha']}")
```

### Compatibility Analysis
```python
from astralmath import calculate_compatibility

# Calculate relationship compatibility
compatibility = calculate_compatibility(chart1, chart2)
print(f"Compatibility score: {compatibility['total_score']}/36")
```

### Chart Visualization
```python
from astralmath import draw_north_indian_chart, draw_south_indian_chart

# Draw traditional chart styles
draw_north_indian_chart(chart, 'north_chart.png')
draw_south_indian_chart(chart, 'south_chart.png')
```

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Acknowledgments

- **Swiss Ephemeris** - Astronomical calculations
- **OpenAI** - AI-powered interpretations
- **Vedic Tradition** - Traditional astrological knowledge
- **Open Source Community** - Development tools and libraries

## Support

- **Documentation**: [docs/](docs/) directory
- **Issues**: [GitHub Issues](https://github.com/Skelf-Research/astralmath/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Skelf-Research/astralmath/discussions)

---

*AstralMath combines ancient Vedic wisdom with modern technology to provide accurate, accessible astrological analysis.*
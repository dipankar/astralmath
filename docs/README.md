# AstralMath Documentation

Welcome to the comprehensive documentation for AstralMath, a complete Vedic astrology toolkit with Python library, CLI, Web API, and Web UI components.

## Quick Start

### Installation
```bash
# Install the core library
uv sync --all-extras

# Install UI dependencies
cd astralmath-ui
npm install
```

### Basic Usage
```python
from astralmath import VedicChart
from datetime import datetime
import pytz

# Generate a birth chart
birth_time = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
chart = VedicChart(birth_time, 28.6139, 77.2090, 'Asia/Kolkata')
```

## Documentation Index

### 📚 Core Documentation
- **[API Reference](API_REFERENCE.md)** - Complete API documentation for all components
- **[Astrology Calculations](ASTROLOGY_CALCULATIONS.md)** - Detailed documentation of all astrological calculations, formulas, and interpretations
- **[Architecture](ARCHITECTURE.md)** - System design, data flow, and technical architecture

### 🛠️ Component Guides
- **[CLI Documentation](CLI_SUMMARY.md)** - Command-line interface usage and examples
- **[Web Service Documentation](WEB_SERVICE_SUMMARY.md)** - RESTful API endpoints and integration
- **[Web UI Documentation](UI_SUMMARY.md)** - SvelteKit web interface features and usage

### 📋 Project Information
- **[Development Plan](DEVELOPMENT_PLAN.md)** - Project roadmap and development timeline
- **[Final Project Summary](FINAL_PROJECT_SUMMARY.md)** - Complete project overview and accomplishments
- **[Testing Guide](TESTING.md)** - Testing framework and procedures
- **[TODO List](TODO.md)** - Future development plans and feature requests

## Features Overview

### Core Library
- Comprehensive Vedic astrology calculations
- Birth chart generation with planetary positions
- House calculations (Placidus system)
- Nakshatra determination and aspect calculations
- Dasha period calculations (Vimshottari system)
- Yoga detection and compatibility analysis
- Shadbala, Ashtakavarga, and Jaimini features
- AI-powered interpretations via OpenAI

### Command-Line Interface
- Chart generation with visualization
- Planetary position display
- Compatibility analysis
- Transit calculations
- Export capabilities

### Web API
- RESTful endpoints for all calculations
- Automatic API documentation (OpenAPI/Swagger)
- CORS-enabled for web integration
- JSON request/response format

### Web UI
- Modern SvelteKit-based interface
- Responsive design for all devices
- Interactive chart exploration
- Real-time form validation
- Integration with Web API

## Getting Started by Component

### Using the Python Library
```python
# Basic chart generation
from astralmath import VedicChart, draw_north_indian_chart

chart = VedicChart(date, latitude, longitude, timezone)
draw_north_indian_chart(chart, 'chart.png')

# Access chart data
print(f"Ascendant: {chart.ascendant}")
print(f"Sun sign: {chart.planets['SU'].sign}")
print(f"Moon nakshatra: {chart.planets['MO'].nakshatra.name}")
```

### Using the CLI
```bash
# Generate a chart
astralmath chart --year 1990 --month 5 --day 15 --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata

# Show planetary positions
astralmath planets --year 1990 --month 5 --day 15 --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata
```

### Using the Web API
```bash
# Start the web service
uv run uvicorn astralmath.web:app --host 0.0.0.0 --port 8000

# Generate chart via API
curl -X POST "http://localhost:8000/chart" \
  -H "Content-Type: application/json" \
  -d '{"year": 1990, "month": 5, "day": 15, "hour": 14, "minute": 30, "latitude": 28.6139, "longitude": 77.2090, "timezone": "Asia/Kolkata"}'
```

### Using the Web UI
```bash
# Start the development server
cd astralmath-ui
npm run dev

# Access the UI at http://localhost:5173
```

## Key Concepts

### Vedic Astrology Fundamentals
- **Sidereal Zodiac**: Uses fixed stars as reference (vs. tropical zodiac)
- **Ayanamsa**: Precession correction (Lahiri ayanamsa used)
- **Houses**: 12 divisions representing life areas
- **Nakshatras**: 27 lunar mansions for detailed analysis
- **Dashas**: Planetary periods indicating timing of events

### Calculation Accuracy
- Swiss Ephemeris for astronomical precision
- Arc-second accuracy for planetary positions
- Proper timezone and location handling
- Traditional Vedic calculation methods

### Chart Components
- **Planetary Positions**: 9 celestial bodies (including lunar nodes)
- **House System**: Placidus house calculation
- **Aspects**: Planetary relationships and influences
- **Yogas**: Special planetary combinations
- **Dignities**: Planetary strength and weakness

## Supported Calculations

### Core Calculations
- Planetary positions (tropical → sidereal conversion)
- House cusps and planetary house assignments
- Nakshatra and pada calculations
- Planetary aspects and orbs
- Basic and advanced yoga detection

### Advanced Features
- Vimshottari dasha system with sub-periods
- Shadbala (six-fold planetary strength)
- Ashtakavarga (benefic point system)
- Sarvatobhadra Chakra analysis
- Jaimini astrology features
- Compatibility analysis (Guna Milan)

### AI Integration
- OpenAI-powered chart interpretations
- Contextual explanations of astrological factors
- Natural language descriptions of planetary influences
- Personalized insights based on chart analysis

## Development and Contribution

### Technology Stack
- **Backend**: Python 3.11+, FastAPI, Swiss Ephemeris
- **Frontend**: SvelteKit, Vite, modern JavaScript
- **Dependencies**: uv (Python), npm (Node.js)
- **Testing**: pytest, component testing

### Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes with tests
4. Submit a pull request
5. Follow the coding standards in the codebase

### Development Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/astralmath.git
cd astralmath

# Install Python dependencies
uv sync --all-extras

# Install UI dependencies
cd astralmath-ui
npm install

# Run tests
uv run pytest
```

## Support and Resources

### Documentation
- Complete API reference with examples
- Detailed calculation documentation
- Architecture and design decisions
- Component-specific guides

### Examples
- Sample birth charts and interpretations
- CLI usage examples
- API integration patterns
- UI component demonstrations

### Community
- GitHub Issues for bug reports
- Feature requests and discussions
- Contribution guidelines
- Code of conduct

## License and Acknowledgments

### License
MIT License - see LICENSE file for details

### Acknowledgments
- Swiss Ephemeris for astronomical calculations
- OpenAI for AI-powered interpretations
- Traditional Vedic astrology texts and teachers
- Open source community contributions

---

*This documentation is continuously updated. For the latest information, please check the individual component documentation files.*
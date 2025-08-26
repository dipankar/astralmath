# AstroGuide

AstroGuide is a comprehensive Vedic astrology library and application suite that provides tools for generating birth charts, calculating dashas, analyzing transits, and interpreting astrological data using both traditional methods and modern AI-powered expert interpretations.

## Project Goals

Transform AstroGuide into a complete Python package with:

1. **Core Library**: A well-documented Python library for Vedic astrology calculations
2. **CLI Application**: A command-line interface for quick calculations and chart generation
3. **Web API**: A FastAPI-based RESTful API for integrating astrological calculations into web applications
4. **Web UI**: A modern Svelte-based user interface for interactive chart exploration

## Current Features

- Birth chart generation with planetary positions
- House calculations (Placidus system)
- Nakshatra determination
- Aspect calculations
- Dasha period calculations (Vimshottari system)
- Yoga detection
- Chart visualization (North Indian and South Indian styles)
- Expert interpretations using AI (OpenAI GPT)
- Real-time planetary position updates
- Compatibility analysis
- Shadbala calculations
- Ashtakavarga analysis
- Sarvatobhadra Chakra analysis
- Jaimini astrology features

## Project Structure

```
astroguide/
├── astroguide/           # Core Python package
│   ├── __init__.py       # Package initialization
│   ├── chart.py          # Main chart generation and calculations
│   ├── planets.py        # Planet class and calculations
│   ├── houses.py         # House calculations
│   ├── nakshatras.py     # Nakshatra calculations
│   ├── aspects.py        # Aspect calculations
│   ├── dashas.py         # Dasha calculations
│   ├── yoga.py           # Yoga detection
│   ├── compatibility.py  # Compatibility analysis
│   ├── drawing.py        # Chart visualization
│   ├── interpretation.py # Chart interpretation
│   ├── jaimini.py        # Jaimini astrology features
│   ├── utils.py          # Utility functions
│   ├── real_time_astronomy.py # Real-time planetary positions
│   ├── llm_interface.py  # AI expert interpretations
│   ├── cli.py            # CLI application
│   ├── web.py            # Web service API
│   └── webapp.py         # Web service entry point
├── astroguide-ui/        # SvelteKit web interface
│   ├── src/              # Source code
│   │   ├── lib/          # Shared utilities and API service
│   │   ├── routes/       # Page components
│   │   ├── app.html      # HTML template
│   │   └── app.css       # Global styles
│   ├── package.json      # NPM package configuration
│   ├── svelte.config.js  # SvelteKit configuration
│   └── vite.config.js    # Vite build configuration
├── docs/                 # Documentation
│   ├── README.md         # Documentation index
│   ├── TODO.md           # Development roadmap
│   ├── DEVELOPMENT_PLAN.md # Detailed development plan
│   ├── CLI_SUMMARY.md    # CLI documentation
│   ├── WEB_SERVICE_SUMMARY.md # Web service documentation
│   └── FINAL_PROJECT_SUMMARY.md # Complete project documentation
├── tests/                # Test suite
├── pyproject.toml        # Python package configuration
└── README.md             # This file
```

## Development Status

The AstroGuide project is now complete with all planned components implemented:

1. **Core Library** - Fully functional Python package with comprehensive astrological calculations
2. **CLI Application** - Complete command-line interface with multiple commands
3. **Web API** - RESTful API built with FastAPI with automatic documentation
4. **Web UI** - SvelteKit-based web interface for interactive chart exploration

See the [documentation](docs/) for detailed information about each component.

## Dependencies

- Python 3.11+
- swisseph (Swiss Ephemeris library for astronomical calculations)
- matplotlib (for chart visualization)
- pytz (for timezone handling)
- python-dotenv (for environment variable management)
- requests (for API calls)
- openai (for AI-powered interpretations)
- fastapi (for web service)
- uvicorn (for web service)
- svelte (for web UI)
- sveltekit (for web UI)

## Installation

### Core Library and CLI
```bash
poetry install
```

### Web Service
```bash
poetry install
```

### Web UI
```bash
cd astroguide-ui
npm install
```

## Usage

### CLI Application
```bash
# Generate a birth chart
astroguide chart --year 1990 --month 5 --day 15 --hour 14 --minute 30 --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata

# Show planetary positions
astroguide planets --year 1990 --month 5 --day 15 --hour 14 --minute 30 --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata
```

### Web Service
```bash
# Start the web service
poetry run uvicorn astroguide.web:app --host 0.0.0.0 --port 8000
```

### Web UI
```bash
# Navigate to the UI directory
cd astroguide-ui

# Start the development server
npm run dev
```

## Documentation

Detailed documentation for each component is available in the [docs](docs/) directory:

- [CLI Documentation](docs/CLI_SUMMARY.md)
- [Web Service Documentation](docs/WEB_SERVICE_SUMMARY.md)
- [Complete Project Documentation](docs/FINAL_PROJECT_SUMMARY.md)

## Contributing

We welcome contributions! Please see our [development plan](docs/DEVELOPMENT_PLAN.md) for information on how to contribute to the project.

## License

MIT License

## Acknowledgments

- Swiss Ephemeris for astronomical calculations
- OpenAI for AI-powered interpretations
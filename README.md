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
│   └── llm_interface.py  # AI expert interpretations
├── tests/                # Test suite
├── TODO.md              # Development roadmap
├── DEVELOPMENT_PLAN.md  # Detailed development plan
└── README.md            # This file
```

## Development Status

This project is currently in the planning and refactoring phase. See our [TODO.md](TODO.md) and [DEVELOPMENT_PLAN.md](DEVELOPMENT_PLAN.md) for detailed development roadmap and implementation plan.

## Dependencies

- Python 3.11+
- swisseph (Swiss Ephemeris library for astronomical calculations)
- matplotlib (for chart visualization)
- pytz (for timezone handling)
- python-dotenv (for environment variable management)
- requests (for API calls)
- openai (for AI-powered interpretations)

## Installation

*(Installation instructions will be added once the package is properly structured and published)*

## Usage

*(Usage instructions will be added once the CLI and API are implemented)*

## Contributing

We welcome contributions! Please see our [DEVELOPMENT_PLAN.md](DEVELOPMENT_PLAN.md) for information on how to contribute to the project.

## License

*(License information will be added)*

## Acknowledgments

- Swiss Ephemeris for astronomical calculations
- OpenAI for AI-powered interpretations
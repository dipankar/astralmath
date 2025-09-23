# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AstroGuide is a comprehensive Vedic astrology toolkit with four main components:
1. **Core Python Library** (`astroguide/`) - Vedic astrology calculations using Swiss Ephemeris
2. **CLI Application** - Command-line interface via `astroguide.cli:main`
3. **Web API** (`astroguide/web.py`) - FastAPI-based RESTful service
4. **Vue 3 Web UI** (`astroguide-ui/`) - Modern responsive frontend

## Development Commands

### Python Backend
```bash
# Install dependencies
poetry install

# Run CLI commands
poetry run astroguide chart --year 1990 --month 5 --day 15 --hour 14 --minute 30 --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata
poetry run astroguide planets [same args]
poetry run astroguide compatibility [args for two people]

# Start web API server
poetry run uvicorn astroguide.web:app --host 0.0.0.0 --port 8000

# Run tests
poetry run pytest
poetry run pytest tests/test_specific.py  # single test file
poetry run pytest -k "test_function_name"  # specific test

# Code quality
poetry run black astroguide/  # format code
poetry run flake8 astroguide/  # linting
poetry run mypy astroguide/   # type checking
```

### Vue Frontend
```bash
cd astroguide-ui

# Install dependencies
npm install

# Development server
npm run dev

# Production build
npm run build
npm run preview

# Linting
npm run lint
```

## Architecture Overview

### Core Library Architecture
- **VedicChart** (`chart.py`) - Central orchestrator class that coordinates all calculations
- **Calculation Modules** - Each astrological component has its own module:
  - `planets.py` - Planetary positions using Swiss Ephemeris
  - `houses.py` - House calculations (Placidus system)
  - `nakshatras.py` - 27 lunar mansions with pada divisions
  - `aspects.py` - Planetary aspects and relationships
  - `dashas.py` - Vimshottari dasha system
  - `yoga.py` - Planetary combination detection
  - `compatibility.py` - Guna Milan relationship analysis
- **Swiss Ephemeris Integration** - Uses `pyswisseph` for astronomical precision
- **AI Integration** (`llm_interface.py`) - OpenAI GPT for chart interpretations

### Data Flow
1. Input: Birth date/time/location → Julian Day calculation
2. Swiss Ephemeris → Raw planetary positions
3. Ayanamsa correction → Sidereal coordinates
4. Module calculations → Houses, aspects, dashas, yogas
5. Output: Complete VedicChart object

### Web API Structure
- **FastAPI Application** (`web.py`) - RESTful endpoints
- **Pydantic Models** - Request/response validation
- **CORS Enabled** - Frontend integration
- **Key Endpoints**:
  - `POST /chart` - Generate birth chart
  - `POST /compatibility` - Calculate compatibility
  - `GET /planets/current` - Real-time planetary positions
  - `GET /health` - Service health check

### Vue 3 Frontend Architecture
- **Composition API** - Modern Vue 3 reactive patterns
- **Tailwind CSS** - Utility-first styling with custom design system
- **Vue Router 4** - Client-side routing
- **Component Structure**:
  - `views/` - Page-level components (Home, Chart, Compatibility, About)
  - `components/` - Reusable components (PersonForm)
  - `services/api.js` - Axios-based API client with error handling
  - `composables/` - Vue composition functions (useNotifications)

## Key Configuration

### Environment Variables
- `OPENAI_API_KEY` - For AI-powered interpretations
- `ASTRONOMY_API_KEY` - For real-time planetary data (optional)

### Swiss Ephemeris Setup
- Requires Swiss Ephemeris data files (handled by `pyswisseph`)
- Uses Lahiri ayanamsa for sidereal calculations
- Supports date range: 13,000 BCE to 17,000 CE

### API Integration
- Backend runs on port 8000
- Frontend connects to `http://localhost:8000`
- CORS configured for local development

## Testing Strategy

- **Backend**: pytest with test files in `tests/`
- **Coverage**: Use `poetry run pytest --cov=astroguide`
- **Test Structure**: Each module has corresponding test file
- **Sample Data**: Tests use known birth charts for validation

## Common Development Patterns

### Adding New Astrological Calculations
1. Create new module in `astroguide/`
2. Import and integrate in `chart.py` VedicChart class
3. Add to `__init__.py` exports if public API
4. Create corresponding tests
5. Update web API endpoints if needed

### Frontend Development
- Use Composition API for all new components
- Follow existing naming patterns for CSS classes
- API calls should use the centralized `services/api.js`
- Form components should use reactive validation

### Documentation Updates
All documentation is in `docs/` directory and should be updated when:
- Adding new features or calculations
- Changing API endpoints
- Modifying component architecture
- Adding new CLI commands
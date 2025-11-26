# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AstroGuide is a comprehensive Vedic astrology toolkit with four main components:
1. **Core Python Library** (`astroguide/`) - Vedic astrology calculations using Swiss Ephemeris
2. **CLI Application** - Command-line interface via `astroguide.cli:main`
3. **Web API** (`astroguide/web.py`) - FastAPI-based RESTful service
4. **Vue 3 Web UI** (`astroguide-ui/`) - Modern responsive frontend

## Development Commands

**🚀 Quick Start with Makefile:**
```bash
# See all available commands
make help

# Install all dependencies (backend + frontend)
make install

# Run both backend and frontend in development mode
make dev

# Run backend only (port 8000)
make backend

# Run frontend only (port 5173)
make frontend

# Run tests
make test

# Run with tmux (separate panes)
make dev-tmux
```

### Manual Commands (without Makefile)

#### Python Backend
```bash
# Install dependencies
uv sync

# Run CLI commands
uv run astroguide chart --year 1990 --month 5 --day 15 --hour 14 --minute 30 --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata
uv run astroguide planets [same args]
uv run astroguide compatibility [args for two people]

# Start web API server
uv run uvicorn astroguide.web:app --host 0.0.0.0 --port 8000 --reload

# Run tests
uv run pytest
uv run pytest tests/test_specific.py  # single test file
uv run pytest -k "test_function_name"  # specific test
uv run pytest --cov=astroguide  # with coverage

# Code quality
uv run black astroguide/  # format code
uv run ruff check astroguide/  # linting
```

#### Vue Frontend
```bash
cd astroguide-ui

# Install dependencies
npm install

# Development server (port 5173)
npm run dev

# Production build
npm run build
npm run preview

# Linting
npm run lint
```

## Architecture Overview

### Core Library Architecture (Refactored)
The codebase follows a clean, layered architecture:

**Data Layer** (`astroguide/data/`)
- `zodiac.py` - Zodiac sign definitions, rulers, exaltations
- `nakshatras_data.py` - 27 nakshatras with attributes
- `planet_constants.py` - Dasha years, compatibility constants

**Calculation Layer** (`astroguide/calculations/`)
- `dasha.py` - Vimshottari dasha calculation
- `ashtakavarga.py` - Ashtakavarga points
- `transits.py` - Transit calculations and interpretations
- `strength.py` - Shadbala (planetary strength)
- `chakra.py` - Sarvatobhadra chakra

**Interpretation Layer** (`astroguide/interpretations/`)
- `chart_interpreter.py` - Text interpretations for charts and planets

**Service Layer** (`astroguide/services/`)
- `chart_service.py` - Business logic for chart operations
- `response_formatters.py` - Format domain objects for API responses

**Domain Models**
- `chart.py` - VedicChart orchestrator (uses ChartBuilder)
- `chart_builder.py` - Builder pattern for flexible chart creation
- `planets.py` - Planet class with behavior methods
- `houses.py` - House class with behavior methods
- `nakshatras.py` - Nakshatra definitions
- `aspects.py` - Planetary aspects
- `yoga.py` - Yoga detection
- `compatibility.py` - Guna Milan calculations

**Supporting Components**
- Swiss Ephemeris Integration via `pyswisseph`
- AI Integration (`llm_interface.py`) - OpenAI GPT interpretations
- CLI (`cli.py`) - Command-line interface
- Web API (`web.py`) - FastAPI REST endpoints

### Data Flow
1. Input: Birth date/time/location → Julian Day calculation
2. Swiss Ephemeris → Raw planetary positions
3. Ayanamsa correction → Sidereal coordinates
4. Module calculations → Houses, aspects, dashas, yogas
5. Output: Complete VedicChart object

### Web API Structure
- **FastAPI Application** (`web.py`) - RESTful endpoints with service layer
- **Pydantic Models** - Request/response validation
- **Service Layer Integration** - Uses ChartService and response formatters
- **CORS Enabled** - Frontend integration
- **Key Endpoints**:
  - `POST /chart` - Generate birth chart (returns planets as dict for UI)
  - `POST /compatibility` - Calculate compatibility (Guna Milan scores)
  - `POST /chart/interpretation` - Get detailed chart interpretation
  - `POST /planets/detail` - Get detailed planet information
  - `GET /health` - Service health check

**API Response Format:**
- `/chart` returns planets as object: `{SU: {...}, MO: {...}}` for easy UI access
- `/compatibility` includes `total_score` and `detailed_scores` for UI components
- All dashas use `start_date` and `end_date` fields (UI compatibility)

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
- **Coverage**: Use `uv run pytest --cov=astroguide`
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
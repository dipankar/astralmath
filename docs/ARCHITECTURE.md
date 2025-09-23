# AstroGuide Architecture Documentation

## System Overview

AstroGuide is built as a layered architecture with four main components:

```
┌─────────────────────────────────────────────────┐
│                  Web UI (Svelte)                │
├─────────────────────────────────────────────────┤
│              Web API (FastAPI)                  │
├─────────────────────────────────────────────────┤
│               CLI Application                   │
├─────────────────────────────────────────────────┤
│              Core Library (Python)              │
├─────────────────────────────────────────────────┤
│            Swiss Ephemeris (C Library)          │
└─────────────────────────────────────────────────┘
```

## Core Library Architecture

### Module Organization

```
astroguide/
├── __init__.py          # Package exports
├── chart.py             # Main VedicChart class
├── planets.py           # Planet calculations
├── houses.py            # House system
├── nakshatras.py        # Nakshatra calculations
├── aspects.py           # Aspect calculations
├── dashas.py            # Dasha system
├── yoga.py              # Yoga detection
├── compatibility.py     # Compatibility analysis
├── drawing.py           # Chart visualization
├── interpretation.py    # Chart interpretation
├── utils.py             # Utility functions
├── jaimini.py           # Jaimini astrology
├── real_time_astronomy.py # Real-time data
├── llm_interface.py     # AI interpretations
├── cli.py               # Command-line interface
├── web.py               # Web API
└── webapp.py            # Web application entry
```

### Core Classes

#### VedicChart
- **Purpose**: Central orchestrator for all calculations
- **Dependencies**: All calculation modules
- **Responsibilities**:
  - Coordinate planetary calculations
  - Manage house assignments
  - Trigger aspect calculations
  - Generate interpretations

#### Planet
- **Purpose**: Represent planetary positions and properties
- **Key Methods**:
  - Sign calculation
  - Dignity determination (exaltation, debilitation, etc.)
  - Nakshatra assignment

#### House
- **Purpose**: Represent houses and contain planets
- **Key Methods**:
  - Planet containment logic
  - Sign determination

#### Nakshatra
- **Purpose**: Lunar mansion calculations
- **Key Features**:
  - 27 Nakshatras with rulers
  - Pada calculations
  - Quality assignments

## Data Flow

### Chart Generation Process

```
Input Parameters → Julian Day → Planetary Positions → Ayanamsa Correction
     ↓
Sidereal Positions → Sign Assignment → House Assignment → Nakshatra Calculation
     ↓
Aspects → Dashas → Yogas → Shadbala → Interpretations
```

### Calculation Dependencies

```mermaid
graph TD
    A[Input Date/Location] --> B[Julian Day]
    B --> C[Planetary Positions]
    C --> D[Ayanamsa Correction]
    D --> E[Sidereal Positions]
    E --> F[Sign Assignment]
    E --> G[House Assignment]
    E --> H[Nakshatra Calculation]
    F --> I[Aspects]
    H --> J[Dashas]
    I --> K[Yogas]
    G --> K
    F --> L[Shadbala]
    K --> M[Interpretations]
    L --> M
```

## Component Interfaces

### CLI Interface
- **Framework**: argparse
- **Commands**: chart, planets, compatibility, transits
- **Output**: Text tables, chart images
- **Error Handling**: User-friendly messages

### Web API Interface
- **Framework**: FastAPI
- **Endpoints**: RESTful design
- **Documentation**: Automatic OpenAPI/Swagger
- **Authentication**: Not implemented (future feature)
- **CORS**: Enabled for web UI integration

### Web UI Interface
- **Framework**: SvelteKit
- **Architecture**: Component-based
- **State Management**: Svelte reactivity
- **API Integration**: Fetch-based service layer
- **Styling**: Custom CSS

## External Dependencies

### Swiss Ephemeris
- **Purpose**: Astronomical calculations
- **Accuracy**: Arc-second precision
- **Data Range**: 13,000 BCE to 17,000 CE
- **Integration**: Python pyswisseph binding

### OpenAI Integration
- **Purpose**: AI-powered interpretations
- **Model**: GPT-3.5/4
- **Usage**: Chart interpretation and explanations
- **Fallback**: Traditional interpretations

### Real-time Astronomy
- **Data Source**: Astronomy APIs
- **Purpose**: Current planetary positions
- **Update Frequency**: Real-time
- **Caching**: Not implemented

## Security Considerations

### Input Validation
- Date range validation
- Geographic coordinate bounds
- Timezone validation
- SQL injection prevention (not applicable)

### API Security
- Input sanitization
- Rate limiting (not implemented)
- HTTPS enforcement (deployment)
- CORS configuration

### Data Privacy
- No user data persistence
- Ephemeral calculations
- No personal information storage

## Performance Characteristics

### Calculation Performance
- **Chart Generation**: ~100ms
- **Compatibility Analysis**: ~200ms
- **Memory Usage**: <50MB per calculation
- **CPU Usage**: Minimal (single-threaded)

### Scaling Considerations
- **Stateless**: No session storage
- **Concurrent**: Thread-safe calculations
- **Caching**: Potential for ephemeris caching
- **Load Balancing**: API can be horizontally scaled

## Error Handling Strategy

### Validation Errors
- Input parameter validation
- Graceful error messages
- Fallback to default values where appropriate

### Calculation Errors
- Swiss Ephemeris error handling
- Missing data graceful degradation
- Logging for debugging

### API Error Responses
- HTTP status codes
- Structured error messages
- Client-friendly error descriptions

## Testing Architecture

### Unit Testing
- **Framework**: pytest
- **Coverage**: Core calculation functions
- **Mocking**: External dependencies (Swiss Ephemeris)

### Integration Testing
- **API Testing**: Full request/response cycle
- **CLI Testing**: Command execution
- **Chart Generation**: End-to-end validation

### Test Data
- Known birth chart examples
- Edge cases (date boundaries, geographic extremes)
- Regression test cases

## Deployment Architecture

### Development
- **Python**: Poetry for dependency management
- **Node.js**: npm for UI dependencies
- **Local**: uvicorn development server

### Production
- **Web API**: Docker containerization
- **Web UI**: Static file serving
- **Reverse Proxy**: nginx recommended
- **Process Management**: systemd or Docker

## Configuration Management

### Environment Variables
- `OPENAI_API_KEY`: AI interpretation service
- `ASTRONOMY_API_KEY`: Real-time data service
- `PORT`: Web service port
- `HOST`: Web service host

### Configuration Files
- `pyproject.toml`: Python dependencies
- `package.json`: Node.js dependencies
- `vite.config.js`: UI build configuration

## Extensibility Points

### New Calculation Modules
- Follow existing module patterns
- Implement core interfaces
- Add to VedicChart orchestration

### Additional APIs
- REST endpoint expansion
- GraphQL potential
- WebSocket for real-time updates

### UI Extensions
- New chart visualizations
- Additional analysis views
- Mobile app potential

## Documentation Strategy

### Code Documentation
- **Docstrings**: All public functions
- **Type Hints**: Full type annotation
- **Comments**: Complex calculation explanations

### API Documentation
- **OpenAPI**: Automatic generation
- **Examples**: Request/response samples
- **Error Codes**: Complete reference

### User Documentation
- **Installation**: Step-by-step guides
- **Usage**: Command examples
- **Concepts**: Astrological explanations

This architecture documentation provides a comprehensive view of AstroGuide's design decisions, component interactions, and technical implementation details.
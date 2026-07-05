# API Reference Overview

This section provides detailed documentation of all public classes, functions, and modules in AstralMath.

## Module Structure

```
astralmath/
├── __init__.py          # Public API exports
├── chart.py             # VedicChart class
├── chart_builder.py     # ChartBuilder pattern
├── planets.py           # Planet class
├── houses.py            # House class
├── nakshatras.py        # Nakshatra definitions
├── aspects.py           # Aspect calculations
├── yoga.py              # Yoga detection
├── compatibility.py     # Guna Milan
├── cli.py               # CLI application
├── web.py               # FastAPI application
├── llm_interface.py     # AI integration
├── data/                # Static data
│   ├── zodiac.py
│   ├── nakshatras_data.py
│   └── planet_constants.py
├── calculations/        # Pure calculation functions
│   ├── dasha.py
│   ├── ashtakavarga.py
│   ├── transits.py
│   ├── strength.py
│   └── chakra.py
├── interpretations/     # Text interpretation
│   └── chart_interpreter.py
└── services/           # Business logic
    ├── chart_service.py
    └── response_formatters.py
```

## Public API

The main public API is exposed through `astralmath/__init__.py`:

```python
from astralmath import (
    # Core classes
    VedicChart,
    Planet,
    House,
    Nakshatra,

    # Functions
    calculate_compatibility,
    interpret_chart,
    draw_north_indian_chart,
    draw_south_indian_chart,
)
```

## Quick Reference

### Classes

| Class | Description | Documentation |
|-------|-------------|---------------|
| `VedicChart` | Main birth chart class | [VedicChart](vedic-chart.md) |
| `Planet` | Planetary position and properties | [Planets](planets.md) |
| `House` | House/bhava information | [Houses](houses.md) |
| `Nakshatra` | Lunar mansion data | [Nakshatras](../user-guide/nakshatras.md) |

### Functions

| Function | Description |
|----------|-------------|
| `calculate_compatibility(chart1, chart2)` | Guna Milan compatibility |
| `interpret_chart(chart)` | AI-powered interpretation |
| `draw_north_indian_chart(chart, path)` | Generate North Indian chart image |
| `draw_south_indian_chart(chart, path)` | Generate South Indian chart image |

## Type Hints

AstralMath uses Python type hints throughout:

```python
from datetime import datetime
from typing import Dict, List, Optional

def generate_chart(
    birth_time: datetime,
    latitude: float,
    longitude: float,
    timezone: str
) -> VedicChart:
    ...
```

## Constants

### Planet Codes

```python
PLANET_CODES = {
    'SU': 'Sun',
    'MO': 'Moon',
    'MA': 'Mars',
    'ME': 'Mercury',
    'JU': 'Jupiter',
    'VE': 'Venus',
    'SA': 'Saturn',
    'RA': 'Rahu',
    'KE': 'Ketu'
}
```

### Sign Numbers

```python
SIGNS = {
    1: 'Aries', 2: 'Taurus', 3: 'Gemini',
    4: 'Cancer', 5: 'Leo', 6: 'Virgo',
    7: 'Libra', 8: 'Scorpio', 9: 'Sagittarius',
    10: 'Capricorn', 11: 'Aquarius', 12: 'Pisces'
}
```

## Error Handling

All public APIs raise standard Python exceptions:

```python
from astralmath import VedicChart

try:
    chart = VedicChart(birth_time, lat, lon, timezone)
except ValueError as e:
    # Invalid input parameters
    print(f"Input error: {e}")
except RuntimeError as e:
    # Calculation/ephemeris errors
    print(f"Calculation error: {e}")
```

## Thread Safety

- `VedicChart` objects are immutable after creation
- Multiple charts can be created concurrently
- Ephemeris calculations use thread-local storage

## Performance

- Chart generation: ~50ms typical
- Compatibility calculation: ~100ms typical
- AI interpretation: 2-5 seconds (API call)

## Versioning

API follows semantic versioning:

- **Major**: Breaking changes
- **Minor**: New features, backward compatible
- **Patch**: Bug fixes

Current version: `0.1.0`

## Sections

- [VedicChart](vedic-chart.md) - Core chart class
- [Planets](planets.md) - Planet class and methods
- [Houses](houses.md) - House class
- [Calculations](calculations.md) - Calculation modules

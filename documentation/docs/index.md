# AstroGuide

**A comprehensive Vedic astrology toolkit for accurate birth chart calculations, interpretations, and analysis.**

---

## What is AstroGuide?

AstroGuide is a powerful Python library and web application for Vedic (Jyotish) astrology. It provides precise astronomical calculations using the Swiss Ephemeris, combined with traditional Vedic astrological interpretations.

<div class="grid cards" markdown>

-   :material-chart-arc:{ .lg .middle } __Birth Charts__

    ---

    Generate accurate Vedic birth charts with planetary positions, houses, and aspects.

    [:octicons-arrow-right-24: Learn more](user-guide/birth-charts.md)

-   :material-moon-waning-crescent:{ .lg .middle } __Nakshatras__

    ---

    Explore the 27 lunar mansions and their significance in your chart.

    [:octicons-arrow-right-24: Learn more](user-guide/nakshatras.md)

-   :material-calendar-clock:{ .lg .middle } __Dasha System__

    ---

    Calculate Vimshottari dasha periods for timing predictions.

    [:octicons-arrow-right-24: Learn more](user-guide/dashas.md)

-   :material-heart:{ .lg .middle } __Compatibility__

    ---

    Analyze relationship compatibility using Guna Milan scoring.

    [:octicons-arrow-right-24: Learn more](user-guide/compatibility.md)

</div>

## Features

- **Precise Calculations** - Swiss Ephemeris for astronomical accuracy
- **Complete System** - Planets, houses, nakshatras, aspects, dashas, yogas
- **Multiple Interfaces** - Python library, CLI, Web API, Web UI
- **AI Integration** - OpenAI-powered chart interpretations
- **Vedic Tradition** - Authentic calculations with modern technology

## Quick Example

```python
from astroguide import VedicChart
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

## Getting Started

New to AstroGuide? Start here:

1. [Installation Guide](getting-started/installation.md) - Set up AstroGuide on your system
2. [Quick Start](getting-started/quickstart.md) - Generate your first birth chart
3. [Configuration](getting-started/configuration.md) - Configure API keys and settings

## Choose Your Interface

AstroGuide offers multiple ways to access its functionality:

| Interface | Best For | Get Started |
|-----------|----------|-------------|
| **Python Library** | Integration into Python applications | [Documentation](interfaces/python-library.md) |
| **CLI** | Quick calculations from terminal | [Documentation](interfaces/cli.md) |
| **Web API** | Building web applications | [Documentation](interfaces/web-api.md) |
| **Web UI** | Interactive browser-based analysis | [Documentation](interfaces/web-ui.md) |

## Supported Calculations

### Core Features
- Planetary positions in sidereal coordinates
- Placidus house system
- 27 Nakshatras with pada divisions
- Traditional and modern aspects
- Vimshottari dasha system

### Advanced Features
- Raja, Dhana, and other Yogas
- Shadbala (planetary strength)
- Ashtakavarga points
- Jaimini system support
- Guna Milan compatibility

## Requirements

- Python 3.11 or higher
- Node.js 16+ (for Web UI only)

## Support

- **Documentation**: You're reading it!
- **Issues**: [GitHub Issues](https://github.com/yourusername/astroguide/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/astroguide/discussions)

---

*AstroGuide combines ancient Vedic wisdom with modern technology to provide accurate, accessible astrological analysis.*

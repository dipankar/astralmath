# Python Library

AstralMath's Python library provides full access to all Vedic astrology calculations for integration into your applications.

## Installation

```bash
# Using uv (recommended)
uv add astralmath

# Using pip
pip install astralmath
```

## Quick Start

```python
from astralmath import VedicChart
from datetime import datetime
import pytz

# Create a birth chart
tz = pytz.timezone('Asia/Kolkata')
birth_time = datetime(1990, 5, 15, 14, 30, tzinfo=tz)

chart = VedicChart(
    birth_time,
    latitude=28.6139,
    longitude=77.2090,
    timezone='Asia/Kolkata'
)

# Access chart data
print(f"Ascendant: {chart.ascendant:.2f}°")
```

## Core Classes

### VedicChart

The main class for generating birth charts:

```python
from astralmath import VedicChart

chart = VedicChart(
    date=birth_time,      # datetime with timezone
    lat=28.6139,          # latitude
    lon=77.2090,          # longitude
    timezone='Asia/Kolkata'
)
```

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `planets` | dict | Planet objects keyed by code (SU, MO, etc.) |
| `houses` | list | 12 House objects |
| `ascendant` | float | Ascendant longitude |
| `aspects` | list | Aspect objects |
| `dashas` | list | Dasha period objects |
| `yogas` | list | Detected yoga objects |
| `shadbala` | dict | Planetary strength scores |
| `ashtakavarga` | dict | Ashtakavarga points |
| `vimshottari_dasha` | dict | Current dasha info |

### Planet

Represents a celestial body:

```python
sun = chart.planets['SU']

sun.name           # 'SU'
sun.longitude      # 54.25 (degrees)
sun.sign           # 2 (Taurus)
sun.house          # 9
sun.nakshatra      # Nakshatra object
```

#### Methods

```python
planet.get_exaltation_sign()    # Returns exaltation sign number
planet.get_debilitation_sign()  # Returns debilitation sign number
planet.get_own_sign()           # Returns own sign number
planet.get_moolatrikona_sign()  # Returns moolatrikona sign
```

### House

Represents a house (bhava):

```python
first_house = chart.houses[0]

first_house.number     # 1
first_house.longitude  # House cusp longitude
first_house.sign       # Sign on cusp
first_house.planets    # List of planets in house
```

### Nakshatra

Represents a lunar mansion:

```python
moon_nakshatra = chart.planets['MO'].nakshatra

moon_nakshatra.name    # 'Rohini'
moon_nakshatra.index   # 3
moon_nakshatra.ruler   # 'MO' (Moon)
moon_nakshatra.pada    # 2 (quarter 1-4)
```

## Compatibility

Calculate relationship compatibility:

```python
from astralmath import calculate_compatibility

# Create two charts
chart1 = VedicChart(birth_time1, lat1, lon1, tz1)
chart2 = VedicChart(birth_time2, lat2, lon2, tz2)

# Calculate
result = calculate_compatibility(chart1, chart2)

print(f"Score: {result['total_score']}/36")
print(f"Percentage: {result['percentage']:.1f}%")

# Detailed scores
for kuta, score in result['detailed_scores'].items():
    print(f"{kuta}: {score}")
```

## Chart Visualization

Generate chart images:

```python
from astralmath import draw_north_indian_chart, draw_south_indian_chart

# North Indian style
draw_north_indian_chart(chart, 'north_chart.png')

# South Indian style
draw_south_indian_chart(chart, 'south_chart.png')
```

## AI Interpretation

Get AI-powered chart analysis:

```python
from astralmath import interpret_chart
import os

# Ensure OPENAI_API_KEY is set
os.environ['OPENAI_API_KEY'] = 'your-api-key'

interpretation = interpret_chart(chart)

print(interpretation['summary'])
print(interpretation['personality'])
print(interpretation['career'])
```

## ChartBuilder Pattern

For advanced use cases, use the builder pattern:

```python
from astralmath.chart_builder import ChartBuilder

chart = (ChartBuilder()
    .set_datetime(birth_time)
    .set_location(28.6139, 77.2090)
    .set_timezone('Asia/Kolkata')
    .build())
```

## Working with Dates

Always use timezone-aware datetime objects:

```python
import pytz
from datetime import datetime

# Method 1: Create with timezone
tz = pytz.timezone('Asia/Kolkata')
dt = tz.localize(datetime(1990, 5, 15, 14, 30))

# Method 2: Use tzinfo parameter
dt = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.UTC)
dt = dt.astimezone(pytz.timezone('Asia/Kolkata'))
```

## Complete Example

```python
from astralmath import VedicChart, calculate_compatibility
from datetime import datetime
import pytz

def analyze_chart(year, month, day, hour, minute, lat, lon, tz_name):
    """Complete chart analysis."""

    # Create chart
    tz = pytz.timezone(tz_name)
    birth_time = tz.localize(datetime(year, month, day, hour, minute))
    chart = VedicChart(birth_time, lat, lon, tz_name)

    # Basic info
    print("=== BIRTH CHART ANALYSIS ===\n")
    print(f"Ascendant: {chart.ascendant:.2f}°")

    # Planets
    print("\n--- Planetary Positions ---")
    for code, planet in chart.planets.items():
        print(f"{code}: {planet.longitude:.2f}° | "
              f"Sign {planet.sign} | "
              f"House {planet.house} | "
              f"{planet.nakshatra.name}")

    # Dashas
    print("\n--- Current Dasha ---")
    dasha = chart.vimshottari_dasha
    print(f"Mahadasha: {dasha['current_mahadasha']}")
    print(f"Antardasha: {dasha['current_antardasha']}")

    # Yogas
    print("\n--- Yogas ---")
    for yoga in chart.yogas[:5]:
        print(f"• {yoga.name}: {yoga.description}")

    return chart

# Usage
chart = analyze_chart(1990, 5, 15, 14, 30, 28.6139, 77.2090, 'Asia/Kolkata')
```

## Error Handling

```python
from astralmath import VedicChart

try:
    chart = VedicChart(birth_time, lat, lon, timezone)
except ValueError as e:
    print(f"Invalid input: {e}")
except Exception as e:
    print(f"Calculation error: {e}")
```

## Performance Tips

1. **Cache charts**: Store generated charts if recalculating frequently
2. **Lazy loading**: Access only needed attributes
3. **Batch processing**: Use list comprehensions for multiple charts

```python
# Efficient batch processing
dates = [...]  # List of birth dates
charts = [VedicChart(dt, lat, lon, tz) for dt in dates]
```

## Next Steps

- [API Reference](../api/overview.md) - Detailed class documentation
- [CLI Commands](cli.md) - Command-line interface
- [Web API](web-api.md) - REST API documentation

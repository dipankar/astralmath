# VedicChart Class

The `VedicChart` class is the primary interface for generating and accessing Vedic birth charts.

## Import

```python
from astroguide import VedicChart
```

## Constructor

```python
VedicChart(
    date: datetime,
    lat: float,
    lon: float,
    timezone: str,
    use_real_time: bool = False,
    astronomy_api_key: Optional[str] = None
)
```

### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `date` | `datetime` | Birth date and time (timezone-aware recommended) |
| `lat` | `float` | Latitude in decimal degrees (-90 to 90) |
| `lon` | `float` | Longitude in decimal degrees (-180 to 180) |
| `timezone` | `str` | IANA timezone name (e.g., 'Asia/Kolkata') |
| `use_real_time` | `bool` | Enable real-time planetary updates (default: False) |
| `astronomy_api_key` | `str` | API key for real-time astronomy data (optional) |

### Example

```python
from astroguide import VedicChart
from datetime import datetime
import pytz

# Create timezone-aware datetime
tz = pytz.timezone('Asia/Kolkata')
birth_time = tz.localize(datetime(1990, 5, 15, 14, 30))

# Create chart
chart = VedicChart(
    date=birth_time,
    lat=28.6139,
    lon=77.2090,
    timezone='Asia/Kolkata'
)
```

## Properties

### ascendant

```python
ascendant: float
```

The ascendant (Lagna) longitude in degrees (0-360).

```python
print(f"Ascendant: {chart.ascendant:.2f}°")
# Output: Ascendant: 156.75°

# Get ascendant sign
ascendant_sign = int(chart.ascendant / 30) + 1
```

### planets

```python
planets: Dict[str, Planet]
```

Dictionary of `Planet` objects keyed by planet code.

```python
# Access a specific planet
sun = chart.planets['SU']
moon = chart.planets['MO']

# Iterate all planets
for code, planet in chart.planets.items():
    print(f"{code}: {planet.longitude:.2f}°")
```

**Planet Codes:**
- `SU` - Sun
- `MO` - Moon
- `MA` - Mars
- `ME` - Mercury
- `JU` - Jupiter
- `VE` - Venus
- `SA` - Saturn
- `RA` - Rahu
- `KE` - Ketu

### houses

```python
houses: List[House]
```

List of 12 `House` objects (index 0 = 1st house).

```python
# Access first house
first_house = chart.houses[0]
print(f"1st house cusp: {first_house.longitude:.2f}°")

# Iterate all houses
for house in chart.houses:
    print(f"House {house.number}: Sign {house.sign}")
```

### aspects

```python
aspects: List[Aspect]
```

List of planetary aspects in the chart.

```python
for aspect in chart.aspects:
    print(f"{aspect.planet1} aspects {aspect.planet2}")
    print(f"  Type: {aspect.type}")
    print(f"  Strength: {aspect.strength}")
```

### dashas

```python
dashas: List[Dasha]
```

List of Vimshottari dasha periods.

```python
for dasha in chart.dashas[:5]:  # First 5 periods
    print(f"{dasha.planet}: {dasha.start_date} to {dasha.end_date}")
```

### yogas

```python
yogas: List[Yoga]
```

List of detected yogas in the chart.

```python
for yoga in chart.yogas:
    print(f"{yoga.name}: {yoga.description}")
```

### vimshottari_dasha

```python
vimshottari_dasha: Dict
```

Current dasha information.

```python
dasha = chart.vimshottari_dasha

print(f"Mahadasha: {dasha['current_mahadasha']}")
print(f"Antardasha: {dasha['current_antardasha']}")
print(f"Remaining: {dasha['remaining_years']:.2f} years")
```

**Dictionary Keys:**
- `current_mahadasha` - Current major period planet code
- `current_antardasha` - Current sub-period planet code
- `remaining_years` - Years remaining in current period

### shadbala

```python
shadbala: Dict[str, float]
```

Shadbala (six-fold strength) scores for each planet.

```python
for planet, strength in chart.shadbala.items():
    print(f"{planet}: {strength:.2f}")
```

### ashtakavarga

```python
ashtakavarga: Dict[str, List[int]]
```

Ashtakavarga points for each planet across 12 houses.

```python
for planet, points in chart.ashtakavarga.items():
    total = sum(points)
    print(f"{planet}: {total} total points")
```

## Methods

The VedicChart class is primarily a data container. Planetary methods are available on the Planet class.

## Calculation Details

### Ayanamsa

Uses Lahiri ayanamsa for sidereal coordinate conversion.

### House System

Uses Placidus house system.

### Ephemeris

Uses Swiss Ephemeris for astronomical calculations.

### Supported Date Range

- Earliest: ~13,000 BCE
- Latest: ~17,000 CE

## Examples

### Complete Chart Analysis

```python
from astroguide import VedicChart
from datetime import datetime
import pytz

# Create chart
tz = pytz.timezone('America/New_York')
birth = tz.localize(datetime(1985, 3, 21, 6, 15))
chart = VedicChart(birth, 40.7128, -74.0060, 'America/New_York')

# Basic information
print(f"Ascendant: {chart.ascendant:.2f}°")
print(f"Ascendant Sign: {int(chart.ascendant / 30) + 1}")

# Sun and Moon
print(f"\nSun: {chart.planets['SU'].sign} sign")
print(f"Moon: {chart.planets['MO'].nakshatra.name} nakshatra")

# Current Dasha
d = chart.vimshottari_dasha
print(f"\nCurrent Period: {d['current_mahadasha']}-{d['current_antardasha']}")

# Yogas
print(f"\nYogas detected: {len(chart.yogas)}")
for yoga in chart.yogas[:3]:
    print(f"  • {yoga.name}")
```

### Comparing Charts

```python
# Create two charts
chart1 = VedicChart(birth1, lat1, lon1, tz1)
chart2 = VedicChart(birth2, lat2, lon2, tz2)

# Compare Moon positions
moon1 = chart1.planets['MO']
moon2 = chart2.planets['MO']

print(f"Chart 1 Moon: {moon1.nakshatra.name}")
print(f"Chart 2 Moon: {moon2.nakshatra.name}")
```

## See Also

- [Planet Class](planets.md)
- [House Class](houses.md)
- [Calculations](calculations.md)

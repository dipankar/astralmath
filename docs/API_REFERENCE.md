# AstroGuide API Reference

## Core Library API

### VedicChart Class

The main class for generating Vedic birth charts.

```python
from astroguide import VedicChart
from datetime import datetime
import pytz

# Create a birth chart
birth_datetime = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
chart = VedicChart(birth_datetime, 28.6139, 77.2090, 'Asia/Kolkata')
```

#### Constructor Parameters
- `date` (datetime): Birth date and time with timezone
- `lat` (float): Latitude in decimal degrees
- `lon` (float): Longitude in decimal degrees
- `timezone` (str): Timezone string (e.g., 'Asia/Kolkata')
- `use_real_time` (bool, optional): Enable real-time planetary updates
- `astronomy_api_key` (str, optional): API key for real-time astronomy data

#### Properties
- `planets` (dict): Dictionary of Planet objects keyed by planet codes
- `houses` (list): List of House objects (12 houses)
- `ascendant` (float): Ascendant longitude in degrees
- `aspects` (list): List of Aspect objects
- `dashas` (list): List of Dasha objects
- `yogas` (list): List of Yoga objects
- `shadbala` (dict): Shadbala scores for each planet
- `ashtakavarga` (dict): Ashtakavarga calculations
- `vimshottari_dasha` (dict): Detailed Vimshottari dasha information

### Planet Class

Represents a planet with its position and properties.

```python
planet = chart.planets['SU']  # Sun
print(f"Sun is in sign {planet.sign}")
print(f"Sun is in nakshatra {planet.nakshatra.name}")
```

#### Properties
- `name` (str): Planet code (SU, MO, MA, ME, JU, VE, SA, RA, KE)
- `longitude` (float): Ecliptic longitude in degrees
- `sign` (int): Zodiac sign number (1-12)
- `nakshatra` (Nakshatra): Nakshatra object
- `house` (int): House number (1-12)

#### Methods
- `get_moolatrikona_sign()`: Returns moolatrikona sign number
- `get_exaltation_sign()`: Returns exaltation sign number
- `get_own_sign()`: Returns own sign number
- `get_debilitation_sign()`: Returns debilitation sign number

### House Class

Represents a house in the birth chart.

```python
first_house = chart.houses[0]  # 1st house (index 0)
print(f"1st house starts at {first_house.longitude}°")
```

#### Properties
- `number` (int): House number (1-12)
- `longitude` (float): House cusp longitude
- `sign` (int): Sign number of house cusp
- `planets` (list): List of planets in this house

### Nakshatra Class

Represents a Nakshatra (lunar mansion).

```python
moon_nakshatra = chart.planets['MO'].nakshatra
print(f"Moon is in {moon_nakshatra.name}, Pada {moon_nakshatra.pada}")
```

#### Properties
- `name` (str): Nakshatra name
- `index` (int): Nakshatra number (0-26)
- `ruler` (str): Ruling planet code
- `quality` (str): Nakshatra quality
- `pada` (int): Pada number (1-4)

### Compatibility Functions

```python
from astroguide import calculate_compatibility

# Calculate compatibility between two charts
compatibility = calculate_compatibility(chart1, chart2)
print(f"Compatibility score: {compatibility['total_score']}/36")
```

## Chart Drawing Functions

```python
from astroguide import draw_north_indian_chart, draw_south_indian_chart

# Draw North Indian style chart
draw_north_indian_chart(chart, 'north_chart.png')

# Draw South Indian style chart
draw_south_indian_chart(chart, 'south_chart.png')
```

## Web API Endpoints

Base URL: `http://localhost:8000`

### Generate Birth Chart

**POST** `/chart`

```json
{
  "year": 1990,
  "month": 5,
  "day": 15,
  "hour": 14,
  "minute": 30,
  "latitude": 28.6139,
  "longitude": 77.2090,
  "timezone": "Asia/Kolkata"
}
```

**Response:**
```json
{
  "ascendant": 156.75,
  "planets": {
    "SU": {
      "name": "SU",
      "longitude": 54.25,
      "sign": 2,
      "house": 9,
      "nakshatra": "Rohini"
    }
  },
  "houses": [...],
  "aspects": [...],
  "dashas": [...],
  "yogas": [...],
  "interpretation": {...}
}
```

### Calculate Compatibility

**POST** `/compatibility`

```json
{
  "person1": {
    "year": 1990,
    "month": 5,
    "day": 15,
    "hour": 14,
    "minute": 30,
    "latitude": 28.6139,
    "longitude": 77.2090,
    "timezone": "Asia/Kolkata"
  },
  "person2": {
    "year": 1988,
    "month": 8,
    "day": 22,
    "hour": 9,
    "minute": 45,
    "latitude": 19.0760,
    "longitude": 72.8777,
    "timezone": "Asia/Kolkata"
  }
}
```

### Get Current Planetary Positions

**GET** `/planets/current?lat={latitude}&lon={longitude}`

### Health Check

**GET** `/health`

## CLI Commands

### Generate Chart

```bash
astroguide chart --year 1990 --month 5 --day 15 --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata \
  --output chart.png
```

### Show Planetary Positions

```bash
astroguide planets --year 1990 --month 5 --day 15 --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata
```

### Calculate Compatibility

```bash
astroguide compatibility \
  --person1 1990 5 15 14 30 28.6139 77.2090 Asia/Kolkata \
  --person2 1988 8 22 9 45 19.0760 72.8777 Asia/Kolkata
```

### Show Current Transits

```bash
astroguide transits --latitude 28.6139 --longitude 77.2090
```

## Error Handling

### Common Error Codes

- `400 Bad Request`: Invalid input parameters
- `422 Unprocessable Entity`: Validation errors
- `500 Internal Server Error`: Calculation errors

### Exception Types

```python
try:
    chart = VedicChart(date, lat, lon, timezone)
except ValueError as e:
    print(f"Invalid input: {e}")
except Exception as e:
    print(f"Calculation error: {e}")
```

## Constants and Enums

### Planet Codes
```python
PLANETS = {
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
    1: 'Aries', 2: 'Taurus', 3: 'Gemini', 4: 'Cancer',
    5: 'Leo', 6: 'Virgo', 7: 'Libra', 8: 'Scorpio',
    9: 'Sagittarius', 10: 'Capricorn', 11: 'Aquarius', 12: 'Pisces'
}
```

### Nakshatra Names
```python
NAKSHATRAS = [
    "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira",
    "Ardra", "Punarvasu", "Pushya", "Ashlesha", "Magha",
    "Purva Phalguni", "Uttara Phalguni", "Hasta", "Chitra",
    "Swati", "Vishakha", "Anuradha", "Jyeshtha", "Mula",
    "Purva Ashadha", "Uttara Ashadha", "Shravana", "Dhanishta",
    "Shatabhisha", "Purva Bhadrapada", "Uttara Bhadrapada", "Revati"
]
```

## Usage Examples

### Complete Chart Analysis

```python
from astroguide import VedicChart, interpret_chart
from datetime import datetime
import pytz

# Create chart
birth_datetime = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
chart = VedicChart(birth_datetime, 28.6139, 77.2090, 'Asia/Kolkata')

# Get interpretation
interpretation = interpret_chart(chart)

# Print key information
print(f"Ascendant: {chart.ascendant:.2f}°")
print(f"Sun Sign: {chart.planets['SU'].sign}")
print(f"Moon Sign: {chart.planets['MO'].sign}")
print(f"Moon Nakshatra: {chart.planets['MO'].nakshatra.name}")

# Print yogas
for yoga in chart.yogas:
    print(f"Yoga: {yoga.name} - {yoga.description}")
```

### Real-time Transit Analysis

```python
from astroguide.real_time_astronomy import RealTimeAstronomy

# Initialize real-time astronomy
rt_astro = RealTimeAstronomy(api_key="your_api_key")

# Get current planetary positions
current_positions = rt_astro.get_planet_positions(28.6139, 77.2090)

# Compare with natal chart
for planet, position in current_positions.items():
    natal_position = chart.planets[planet.upper()].longitude
    transit_diff = abs(position['longitude'] - natal_position)
    print(f"{planet}: Transit difference {transit_diff:.2f}°")
```

### Dasha Analysis

```python
# Get current dasha
current_dasha = chart.vimshottari_dasha
print(f"Current Mahadasha: {current_dasha['current_mahadasha']}")
print(f"Current Antardasha: {current_dasha['current_antardasha']}")
print(f"Remaining years: {current_dasha['remaining_years']:.2f}")

# Get all dasha periods
for dasha in chart.dashas:
    print(f"{dasha.planet}: {dasha.start_date} to {dasha.end_date}")
```

This API reference provides comprehensive documentation for all available functions, classes, and endpoints in AstroGuide.
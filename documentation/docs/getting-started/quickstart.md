# Quick Start

Get up and running with AstroGuide in minutes.

## Generate Your First Birth Chart

### Using Python

```python
from astroguide import VedicChart
from datetime import datetime
import pytz

# Define birth details
birth_time = datetime(1990, 5, 15, 14, 30)
timezone = pytz.timezone('Asia/Kolkata')
birth_time = timezone.localize(birth_time)

# Location: New Delhi, India
latitude = 28.6139
longitude = 77.2090

# Create the chart
chart = VedicChart(birth_time, latitude, longitude, 'Asia/Kolkata')

# View basic information
print(f"Ascendant: {chart.ascendant:.2f}°")
print(f"Sun Sign: {chart.planets['SU'].sign}")
print(f"Moon Sign: {chart.planets['MO'].sign}")
print(f"Moon Nakshatra: {chart.planets['MO'].nakshatra.name}")
```

### Using the CLI

```bash
astroguide chart \
  --year 1990 --month 5 --day 15 \
  --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 \
  --timezone Asia/Kolkata
```

### Using the Web API

Start the server:
```bash
uv run uvicorn astroguide.web:app --port 8000
```

Make a request:
```bash
curl -X POST http://localhost:8000/chart \
  -H "Content-Type: application/json" \
  -d '{
    "year": 1990, "month": 5, "day": 15,
    "hour": 14, "minute": 30,
    "latitude": 28.6139, "longitude": 77.2090,
    "timezone": "Asia/Kolkata"
  }'
```

## Explore Planetary Positions

```python
# Access all planets
for code, planet in chart.planets.items():
    print(f"{code}: {planet.longitude:.2f}° in sign {planet.sign}")
```

Output:
```
SU: 54.25° in sign 2
MO: 123.45° in sign 5
MA: 89.32° in sign 3
ME: 67.89° in sign 3
JU: 34.56° in sign 2
VE: 78.12° in sign 3
SA: 289.45° in sign 10
RA: 312.67° in sign 11
KE: 132.67° in sign 5
```

## View Dasha Periods

```python
# Get current dasha information
dasha = chart.vimshottari_dasha
print(f"Current Mahadasha: {dasha['current_mahadasha']}")
print(f"Current Antardasha: {dasha['current_antardasha']}")

# View all dasha periods
for period in chart.dashas[:5]:
    print(f"{period.planet}: {period.start_date} to {period.end_date}")
```

## Check Yogas

```python
# View detected yogas
for yoga in chart.yogas:
    print(f"{yoga.name}: {yoga.description}")
```

## Calculate Compatibility

```python
from astroguide import calculate_compatibility

# Create two charts
chart1 = VedicChart(birth_time1, lat1, lon1, tz1)
chart2 = VedicChart(birth_time2, lat2, lon2, tz2)

# Calculate compatibility
result = calculate_compatibility(chart1, chart2)
print(f"Compatibility Score: {result['total_score']}/36")
```

## Start the Web Interface

For a graphical interface:

```bash
# Terminal 1: Start backend
make backend

# Terminal 2: Start frontend
make frontend
```

Access the UI at [http://localhost:5173](http://localhost:5173)

## Common Locations

Here are coordinates for common cities:

| City | Latitude | Longitude | Timezone |
|------|----------|-----------|----------|
| New Delhi | 28.6139 | 77.2090 | Asia/Kolkata |
| Mumbai | 19.0760 | 72.8777 | Asia/Kolkata |
| London | 51.5074 | -0.1278 | Europe/London |
| New York | 40.7128 | -74.0060 | America/New_York |
| Los Angeles | 34.0522 | -118.2437 | America/Los_Angeles |

## Next Steps

- [Birth Charts Guide](../user-guide/birth-charts.md) - Deep dive into chart interpretation
- [CLI Reference](../interfaces/cli.md) - Complete CLI documentation
- [API Reference](../api/overview.md) - Detailed API documentation

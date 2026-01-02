# Birth Charts

A birth chart (Janma Kundali) is the foundation of Vedic astrology. It captures the positions of celestial bodies at the exact moment and place of birth.

## Understanding Birth Charts

A Vedic birth chart consists of:

- **12 Houses (Bhavas)**: Representing different life areas
- **9 Planets (Grahas)**: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu
- **12 Zodiac Signs (Rashis)**: The backdrop against which planets are placed
- **27 Nakshatras**: Lunar mansions providing deeper insights

## Generating a Birth Chart

### Python

```python
from astroguide import VedicChart
from datetime import datetime
import pytz

# Birth details
birth_time = datetime(1990, 5, 15, 14, 30)
timezone = pytz.timezone('Asia/Kolkata')
birth_time = timezone.localize(birth_time)

# Create chart
chart = VedicChart(
    birth_time,
    latitude=28.6139,    # New Delhi
    longitude=77.2090,
    timezone='Asia/Kolkata'
)
```

### CLI

```bash
astroguide chart \
  --year 1990 --month 5 --day 15 \
  --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 \
  --timezone Asia/Kolkata \
  --output my_chart.png
```

## Chart Components

### Ascendant (Lagna)

The ascendant is the zodiac sign rising on the eastern horizon at birth:

```python
print(f"Ascendant: {chart.ascendant:.2f}°")
# Determine ascendant sign (1-12)
ascendant_sign = int(chart.ascendant / 30) + 1
```

### Planets

Access planetary positions:

```python
for code, planet in chart.planets.items():
    print(f"{code}:")
    print(f"  Longitude: {planet.longitude:.2f}°")
    print(f"  Sign: {planet.sign}")
    print(f"  House: {planet.house}")
    print(f"  Nakshatra: {planet.nakshatra.name}")
```

### Houses

Access house information:

```python
for house in chart.houses:
    print(f"House {house.number}:")
    print(f"  Cusp: {house.longitude:.2f}°")
    print(f"  Sign: {house.sign}")
    print(f"  Planets: {[p.name for p in house.planets]}")
```

## The 12 Houses

| House | Sanskrit | Signifies |
|-------|----------|-----------|
| 1st | Lagna | Self, personality, appearance |
| 2nd | Dhana | Wealth, family, speech |
| 3rd | Sahaja | Siblings, courage, communication |
| 4th | Sukha | Home, mother, emotions |
| 5th | Putra | Children, creativity, intelligence |
| 6th | Ari | Enemies, health, service |
| 7th | Yuvati | Marriage, partnerships |
| 8th | Randhra | Longevity, transformation |
| 9th | Dharma | Fortune, father, spirituality |
| 10th | Karma | Career, status, authority |
| 11th | Labha | Gains, friends, aspirations |
| 12th | Vyaya | Losses, spirituality, liberation |

## Aspects (Drishti)

Vedic aspects differ from Western astrology:

```python
for aspect in chart.aspects:
    print(f"{aspect.planet1} aspects {aspect.planet2}")
    print(f"  Type: {aspect.type}")
    print(f"  Strength: {aspect.strength}")
```

### Special Aspects

| Planet | Special Aspects |
|--------|-----------------|
| Mars | 4th, 7th, 8th houses |
| Jupiter | 5th, 7th, 9th houses |
| Saturn | 3rd, 7th, 10th houses |
| Rahu/Ketu | 5th, 7th, 9th houses |

## Chart Styles

AstroGuide supports traditional chart styles:

### North Indian Style

```python
from astroguide import draw_north_indian_chart
draw_north_indian_chart(chart, 'north_chart.png')
```

### South Indian Style

```python
from astroguide import draw_south_indian_chart
draw_south_indian_chart(chart, 'south_chart.png')
```

## Interpretation

Get AI-powered interpretations:

```python
from astroguide import interpret_chart

interpretation = interpret_chart(chart)
print(interpretation['summary'])
print(interpretation['personality'])
print(interpretation['career'])
```

## Best Practices

1. **Accurate Birth Time**: Even a few minutes difference can change the ascendant
2. **Correct Location**: Use precise latitude/longitude
3. **Proper Timezone**: Ensure the timezone matches the birth location
4. **DST Consideration**: Account for daylight saving time if applicable

## Related Topics

- [Planetary Positions](planets.md)
- [Nakshatras](nakshatras.md)
- [Dasha System](dashas.md)
- [Yogas](yogas.md)

# Your First Chart

This tutorial walks you through creating and understanding your first Vedic birth chart with AstroGuide.

## What You'll Learn

- How to create a birth chart
- Understanding the basic components
- Reading planetary positions
- Identifying key features

## Prerequisites

- AstroGuide installed ([Installation Guide](../getting-started/installation.md))
- Birth details: date, time, and location

## Step 1: Gather Birth Information

You'll need:

| Information | Example | Notes |
|-------------|---------|-------|
| Birth Date | May 15, 1990 | Year, month, day |
| Birth Time | 2:30 PM | 24-hour format preferred |
| Birth Place | New Delhi, India | Get coordinates |
| Timezone | Asia/Kolkata | IANA timezone name |

### Finding Coordinates

Use a service like Google Maps to find latitude/longitude:

- **New Delhi**: 28.6139, 77.2090
- **Mumbai**: 19.0760, 72.8777
- **London**: 51.5074, -0.1278
- **New York**: 40.7128, -74.0060

## Step 2: Create the Chart

### Using Python

```python
from astroguide import VedicChart
from datetime import datetime
import pytz

# Step 1: Set up the timezone
timezone_name = 'Asia/Kolkata'
tz = pytz.timezone(timezone_name)

# Step 2: Create the birth time
birth_time = datetime(1990, 5, 15, 14, 30)  # 2:30 PM
birth_time = tz.localize(birth_time)

# Step 3: Define birth location
latitude = 28.6139   # New Delhi
longitude = 77.2090

# Step 4: Generate the chart
chart = VedicChart(birth_time, latitude, longitude, timezone_name)

print("Chart created successfully!")
```

### Using CLI

```bash
astroguide chart \
  --year 1990 --month 5 --day 15 \
  --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 \
  --timezone Asia/Kolkata
```

## Step 3: Explore the Ascendant

The ascendant (Lagna) is the most important point in your chart:

```python
# Get the ascendant
print(f"Ascendant: {chart.ascendant:.2f}°")

# Determine the rising sign
ascendant_sign_number = int(chart.ascendant / 30) + 1

SIGNS = {
    1: 'Aries', 2: 'Taurus', 3: 'Gemini', 4: 'Cancer',
    5: 'Leo', 6: 'Virgo', 7: 'Libra', 8: 'Scorpio',
    9: 'Sagittarius', 10: 'Capricorn', 11: 'Aquarius', 12: 'Pisces'
}

print(f"Rising Sign: {SIGNS[ascendant_sign_number]}")
```

**What does it mean?**

The ascendant sign represents:
- Your outward personality
- How others perceive you
- Your physical constitution
- General life approach

## Step 4: Find Your Sun and Moon Signs

The Sun and Moon are the most significant planets:

```python
# Sun Sign
sun = chart.planets['SU']
print(f"Sun Sign: {SIGNS[sun.sign]}")
print(f"Sun House: {sun.house}")

# Moon Sign
moon = chart.planets['MO']
print(f"Moon Sign: {SIGNS[moon.sign]}")
print(f"Moon Nakshatra: {moon.nakshatra.name}")
```

**Significance:**

| Planet | Represents |
|--------|------------|
| **Sun** | Soul, ego, vitality, father |
| **Moon** | Mind, emotions, mother, nurturing |

## Step 5: View All Planetary Positions

```python
print("\n=== PLANETARY POSITIONS ===\n")

for code, planet in chart.planets.items():
    sign_name = SIGNS[planet.sign]
    print(f"{code}: {sign_name:12s} (House {planet.house}) - {planet.nakshatra.name}")
```

**Sample Output:**
```
SU: Taurus       (House 9) - Rohini
MO: Leo          (House 12) - Magha
MA: Gemini       (House 10) - Mrigashira
ME: Taurus       (House 9) - Rohini
JU: Cancer       (House 11) - Pushya
VE: Aries        (House 8) - Bharani
SA: Capricorn    (House 5) - Shravana
RA: Aquarius     (House 6) - Dhanishta
KE: Leo          (House 12) - Magha
```

## Step 6: Check Your Current Dasha

The dasha system shows the planetary period you're currently experiencing:

```python
dasha = chart.vimshottari_dasha

print("\n=== CURRENT DASHA ===")
print(f"Mahadasha (Major Period): {dasha['current_mahadasha']}")
print(f"Antardasha (Sub-Period): {dasha['current_antardasha']}")
print(f"Time Remaining: {dasha['remaining_years']:.1f} years")
```

## Step 7: Discover Yogas

Yogas are special planetary combinations:

```python
print("\n=== YOGAS DETECTED ===")

if chart.yogas:
    for yoga in chart.yogas:
        print(f"• {yoga.name}")
        print(f"  {yoga.description}")
        print()
else:
    print("No major yogas detected")
```

## Step 8: Save the Chart Image

```python
from astroguide import draw_north_indian_chart

# Save as PNG
draw_north_indian_chart(chart, 'my_birth_chart.png')
print("Chart saved to my_birth_chart.png")
```

## Complete Example

Here's everything together:

```python
from astroguide import VedicChart, draw_north_indian_chart
from datetime import datetime
import pytz

# Configuration
SIGNS = {
    1: 'Aries', 2: 'Taurus', 3: 'Gemini', 4: 'Cancer',
    5: 'Leo', 6: 'Virgo', 7: 'Libra', 8: 'Scorpio',
    9: 'Sagittarius', 10: 'Capricorn', 11: 'Aquarius', 12: 'Pisces'
}

def analyze_chart(year, month, day, hour, minute, lat, lon, tz_name):
    """Generate and analyze a birth chart."""

    # Create chart
    tz = pytz.timezone(tz_name)
    birth_time = tz.localize(datetime(year, month, day, hour, minute))
    chart = VedicChart(birth_time, lat, lon, tz_name)

    # Basic Info
    print("=" * 50)
    print("           VEDIC BIRTH CHART ANALYSIS")
    print("=" * 50)

    # Ascendant
    asc_sign = int(chart.ascendant / 30) + 1
    print(f"\nAscendant: {chart.ascendant:.2f}° ({SIGNS[asc_sign]})")

    # Planets
    print("\n--- Planetary Positions ---")
    for code, planet in chart.planets.items():
        print(f"{code}: {SIGNS[planet.sign]:12s} | House {planet.house:2d} | {planet.nakshatra.name}")

    # Dasha
    print("\n--- Current Dasha ---")
    d = chart.vimshottari_dasha
    print(f"Mahadasha: {d['current_mahadasha']}")
    print(f"Antardasha: {d['current_antardasha']}")

    # Yogas
    if chart.yogas:
        print("\n--- Yogas ---")
        for yoga in chart.yogas[:3]:
            print(f"• {yoga.name}")

    # Save chart
    draw_north_indian_chart(chart, 'birth_chart.png')
    print("\nChart saved to birth_chart.png")

    return chart

# Run analysis
chart = analyze_chart(1990, 5, 15, 14, 30, 28.6139, 77.2090, 'Asia/Kolkata')
```

## What's Next?

Now that you've created your first chart:

1. **Deep Dive**: [Understanding Planets](../user-guide/planets.md)
2. **Timing**: [Understanding Dashas](understanding-dashas.md)
3. **Relationships**: [Compatibility Analysis](compatibility-analysis.md)
4. **API Details**: [VedicChart Reference](../api/vedic-chart.md)

## Troubleshooting

### "Invalid timezone"

Use IANA timezone names like `Asia/Kolkata`, not `IST`.

### "Ephemeris error"

Ensure the date is within the supported range (13,000 BCE to 17,000 CE).

### Chart looks wrong

Double-check:
- Birth time (use 24-hour format)
- Coordinates (latitude/longitude)
- Timezone matches birth location

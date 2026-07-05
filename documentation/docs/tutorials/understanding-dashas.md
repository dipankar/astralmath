# Understanding Dashas

This tutorial teaches you how to work with the Vimshottari Dasha system for timing predictions.

## What You'll Learn

- How the dasha system works
- Finding your current dasha
- Interpreting dasha periods
- Predicting life phases

## The Dasha Concept

Dashas are planetary periods that divide life into phases ruled by different planets. Each phase brings the qualities and significations of its ruling planet into focus.

## The 120-Year Cycle

The Vimshottari system spans 120 years:

```
┌──────────┬──────────┬──────────┐
│  Ketu    │  Venus   │   Sun    │
│ 7 years  │ 20 years │ 6 years  │
├──────────┼──────────┼──────────┤
│  Moon    │  Mars    │  Rahu    │
│ 10 years │ 7 years  │ 18 years │
├──────────┼──────────┼──────────┤
│ Jupiter  │ Saturn   │ Mercury  │
│ 16 years │ 19 years │ 17 years │
└──────────┴──────────┴──────────┘
```

## Finding Your Dasha Periods

### Step 1: Create Your Chart

```python
from astralmath import VedicChart
from datetime import datetime
import pytz

tz = pytz.timezone('Asia/Kolkata')
birth_time = tz.localize(datetime(1990, 5, 15, 14, 30))
chart = VedicChart(birth_time, 28.6139, 77.2090, 'Asia/Kolkata')
```

### Step 2: Get Current Dasha

```python
dasha = chart.vimshottari_dasha

print("Current Dasha Information:")
print(f"  Mahadasha: {dasha['current_mahadasha']}")
print(f"  Antardasha: {dasha['current_antardasha']}")
print(f"  Remaining: {dasha['remaining_years']:.1f} years")
```

### Step 3: View All Dasha Periods

```python
print("\nLife Dasha Periods:")
print("-" * 50)

for period in chart.dashas:
    print(f"{period.planet}: {period.start_date} to {period.end_date}")
```

## How Dasha Starting Point is Determined

Your first dasha depends on where the Moon is at birth:

```python
moon = chart.planets['MO']
nakshatra = moon.nakshatra

print(f"Moon Nakshatra: {nakshatra.name}")
print(f"Nakshatra Lord: {nakshatra.ruler}")
print("Your dasha sequence starts from this planet")
```

### Nakshatra-Dasha Mapping

| Nakshatra Lord | Starting Dasha |
|----------------|----------------|
| Ketu | Ashwini, Magha, Mula |
| Venus | Bharani, P.Phalguni, P.Ashadha |
| Sun | Krittika, U.Phalguni, U.Ashadha |
| Moon | Rohini, Hasta, Shravana |
| Mars | Mrigashira, Chitra, Dhanishta |
| Rahu | Ardra, Swati, Shatabhisha |
| Jupiter | Punarvasu, Vishakha, P.Bhadrapada |
| Saturn | Pushya, Anuradha, U.Bhadrapada |
| Mercury | Ashlesha, Jyeshtha, Revati |

## Balance of Dasha at Birth

At birth, the first dasha is partially elapsed:

```python
moon = chart.planets['MO']
nakshatra_lord = moon.nakshatra.ruler

# Calculate position within nakshatra
nakshatra_start = (moon.nakshatra.index * 13.333333)
position_in_nakshatra = moon.longitude - nakshatra_start
percent_elapsed = position_in_nakshatra / 13.333333

DASHA_YEARS = {
    'KE': 7, 'VE': 20, 'SU': 6, 'MO': 10, 'MA': 7,
    'RA': 18, 'JU': 16, 'SA': 19, 'ME': 17
}

total_years = DASHA_YEARS[nakshatra_lord]
remaining = total_years * (1 - percent_elapsed)

print(f"First Dasha: {nakshatra_lord}")
print(f"Elapsed at birth: {percent_elapsed*100:.1f}%")
print(f"Remaining at birth: {remaining:.1f} years")
```

## Understanding Antardasha

Each mahadasha contains 9 antardashas:

```python
def calculate_antardasha_duration(mahadasha_lord, antardasha_lord):
    """Calculate antardasha duration in years."""
    DASHA_YEARS = {
        'KE': 7, 'VE': 20, 'SU': 6, 'MO': 10, 'MA': 7,
        'RA': 18, 'JU': 16, 'SA': 19, 'ME': 17
    }

    md_years = DASHA_YEARS[mahadasha_lord]
    ad_years = DASHA_YEARS[antardasha_lord]

    return (md_years * ad_years) / 120

# Example: Venus Mahadasha antardashas
print("Venus Mahadasha Antardashas:")
for planet in ['VE', 'SU', 'MO', 'MA', 'RA', 'JU', 'SA', 'ME', 'KE']:
    duration = calculate_antardasha_duration('VE', planet)
    print(f"  Venus-{planet}: {duration:.2f} years")
```

## Interpreting Dasha Effects

### General Planet Significations

```python
PLANET_THEMES = {
    'SU': 'Authority, father, career, health, government',
    'MO': 'Mind, mother, emotions, public, travel',
    'MA': 'Energy, property, siblings, courage, conflicts',
    'ME': 'Communication, business, education, intellect',
    'JU': 'Wisdom, children, fortune, teaching, spirituality',
    'VE': 'Love, luxury, arts, relationships, vehicles',
    'SA': 'Discipline, karma, delays, hard work, longevity',
    'RA': 'Obsession, foreign matters, unconventional, ambition',
    'KE': 'Spirituality, detachment, past karma, losses'
}

current_md = chart.vimshottari_dasha['current_mahadasha']
print(f"\nCurrent Mahadasha: {current_md}")
print(f"Themes: {PLANET_THEMES[current_md]}")
```

### Factor in House Placement

```python
def interpret_dasha(chart, planet_code):
    """Interpret dasha effects based on chart."""
    planet = chart.planets[planet_code]

    print(f"\n{planet_code} Dasha Analysis:")
    print(f"  Planet in House: {planet.house}")
    print(f"  Planet in Sign: {planet.sign}")

    # House-based interpretation
    house_themes = {
        1: 'Self, personality focus',
        2: 'Wealth, family matters',
        3: 'Communication, siblings',
        4: 'Home, mother, property',
        5: 'Children, creativity, romance',
        6: 'Health challenges, service',
        7: 'Relationships, partnerships',
        8: 'Transformation, inheritance',
        9: 'Fortune, father, spirituality',
        10: 'Career advancement, status',
        11: 'Gains, friendships',
        12: 'Expenses, foreign travel, spirituality'
    }

    print(f"  House Theme: {house_themes[planet.house]}")

# Analyze current mahadasha lord
current_md = chart.vimshottari_dasha['current_mahadasha']
interpret_dasha(chart, current_md)
```

## Practical Example: Life Timeline

```python
from datetime import datetime

def create_life_timeline(chart):
    """Create a timeline of major life phases."""

    print("\n" + "=" * 60)
    print("              LIFE DASHA TIMELINE")
    print("=" * 60)

    for i, dasha in enumerate(chart.dashas):
        planet = dasha.planet
        start = dasha.start_date
        end = dasha.end_date

        # Calculate age range
        birth_year = chart.dashas[0].start_date.year
        start_age = start.year - birth_year
        end_age = end.year - birth_year

        print(f"\n{planet} Mahadasha (Age {start_age} - {end_age})")
        print(f"  {start.strftime('%Y-%m-%d')} to {end.strftime('%Y-%m-%d')}")
        print(f"  Theme: {PLANET_THEMES.get(planet, 'Various influences')}")

        # Mark if current
        if i == 0:  # Simplified - check actual current
            print("  >>> CURRENT PERIOD <<<")

create_life_timeline(chart)
```

## Tips for Dasha Analysis

1. **Check Planet Strength**
   - Is the dasha lord exalted or debilitated?
   - What houses does it rule?
   - Who aspects it?

2. **Consider House Lordship**
   - A planet ruling benefic houses gives good results
   - Ruling dusthanas (6, 8, 12) brings challenges

3. **Look at Antardasha Lord**
   - The sub-period lord modifies the mahadasha effects
   - Their relationship matters

4. **Combine with Transits**
   - Current planetary positions affect dasha results

## Complete Analysis Script

```python
from astralmath import VedicChart
from datetime import datetime
import pytz

def full_dasha_analysis(year, month, day, hour, minute, lat, lon, tz_name):
    """Comprehensive dasha analysis."""

    tz = pytz.timezone(tz_name)
    birth_time = tz.localize(datetime(year, month, day, hour, minute))
    chart = VedicChart(birth_time, lat, lon, tz_name)

    # Current situation
    dasha = chart.vimshottari_dasha
    md_lord = dasha['current_mahadasha']
    ad_lord = dasha['current_antardasha']

    print("=" * 60)
    print("           DASHA ANALYSIS REPORT")
    print("=" * 60)

    print(f"\nCurrent Period: {md_lord}-{ad_lord}")
    print(f"Remaining in period: {dasha['remaining_years']:.1f} years")

    # Mahadasha lord analysis
    md_planet = chart.planets[md_lord]
    print(f"\nMahadasha Lord ({md_lord}):")
    print(f"  Position: House {md_planet.house}, Sign {md_planet.sign}")
    print(f"  Nakshatra: {md_planet.nakshatra.name}")

    # Antardasha lord analysis
    ad_planet = chart.planets[ad_lord]
    print(f"\nAntardasha Lord ({ad_lord}):")
    print(f"  Position: House {ad_planet.house}, Sign {ad_planet.sign}")
    print(f"  Nakshatra: {ad_planet.nakshatra.name}")

    # Future periods
    print("\n--- Upcoming Mahadashas ---")
    for period in chart.dashas[:5]:
        print(f"{period.planet}: {period.start_date.year} - {period.end_date.year}")

    return chart

# Run analysis
chart = full_dasha_analysis(1990, 5, 15, 14, 30, 28.6139, 77.2090, 'Asia/Kolkata')
```

## Next Steps

- [Birth Charts](../user-guide/birth-charts.md) - Complete chart understanding
- [Compatibility](compatibility-analysis.md) - Relationship timing
- [Dasha Reference](../user-guide/dashas.md) - Detailed dasha information

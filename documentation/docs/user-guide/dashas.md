# Dasha System

The Vimshottari Dasha system is the most widely used timing technique in Vedic astrology. It divides life into planetary periods that influence different areas of experience.

## Understanding Dashas

- **Mahadasha**: Major period ruled by a planet (6-20 years)
- **Antardasha**: Sub-period within a mahadasha (months to years)
- **Pratyantardasha**: Sub-sub-period (weeks to months)

## The 120-Year Cycle

The Vimshottari system is based on a 120-year cycle:

| Planet | Duration | Sequence |
|--------|----------|----------|
| Ketu | 7 years | 1st |
| Venus | 20 years | 2nd |
| Sun | 6 years | 3rd |
| Moon | 10 years | 4th |
| Mars | 7 years | 5th |
| Rahu | 18 years | 6th |
| Jupiter | 16 years | 7th |
| Saturn | 19 years | 8th |
| Mercury | 17 years | 9th |

**Total: 120 years**

## Calculating Dashas

```python
from astroguide import VedicChart

chart = VedicChart(birth_time, lat, lon, timezone)

# Get current dasha information
dasha_info = chart.vimshottari_dasha
print(f"Current Mahadasha: {dasha_info['current_mahadasha']}")
print(f"Current Antardasha: {dasha_info['current_antardasha']}")
print(f"Remaining years: {dasha_info['remaining_years']:.2f}")

# Get all dasha periods
for dasha in chart.dashas:
    print(f"{dasha.planet}: {dasha.start_date} to {dasha.end_date}")
```

## Dasha Starting Point

The dasha at birth is determined by the Moon's nakshatra:

| Nakshatra Ruler | Starting Dasha |
|-----------------|----------------|
| Ketu | Ashwini, Magha, Mula |
| Venus | Bharani, Purva Phalguni, Purva Ashadha |
| Sun | Krittika, Uttara Phalguni, Uttara Ashadha |
| Moon | Rohini, Hasta, Shravana |
| Mars | Mrigashira, Chitra, Dhanishta |
| Rahu | Ardra, Swati, Shatabhisha |
| Jupiter | Punarvasu, Vishakha, Purva Bhadrapada |
| Saturn | Pushya, Anuradha, Uttara Bhadrapada |
| Mercury | Ashlesha, Jyeshtha, Revati |

## Balance of Dasha

At birth, the dasha is partially elapsed based on the Moon's position within the nakshatra:

```python
# The balance is calculated from Moon's position in nakshatra
moon = chart.planets['MO']
nakshatra_lord = moon.nakshatra.ruler

# Percentage elapsed within nakshatra
degrees_in_nakshatra = moon.longitude % 13.333333
percent_elapsed = degrees_in_nakshatra / 13.333333

# Remaining years in first dasha
total_years = DASHA_YEARS[nakshatra_lord]
remaining = total_years * (1 - percent_elapsed)
```

## Antardasha Calculation

Within each mahadasha, antardashas follow the same sequence starting from the mahadasha lord:

```python
# Example: Venus Mahadasha (20 years)
# Antardashas:
# Venus-Venus, Venus-Sun, Venus-Moon, Venus-Mars,
# Venus-Rahu, Venus-Jupiter, Venus-Saturn, Venus-Mercury, Venus-Ketu
```

The duration is proportional:
```
Antardasha Duration = (Mahadasha years × Antardasha planet years) / 120
```

## Interpreting Dashas

### Mahadasha Effects

Each planet brings its significations to the forefront:

| Planet | Focus Areas |
|--------|-------------|
| **Sun** | Career, authority, father, health |
| **Moon** | Mind, mother, emotions, public |
| **Mars** | Energy, property, siblings, conflicts |
| **Mercury** | Communication, intellect, business |
| **Jupiter** | Wisdom, children, fortune, spirituality |
| **Venus** | Love, luxury, arts, relationships |
| **Saturn** | Discipline, karma, delays, endurance |
| **Rahu** | Worldly ambition, obsession, foreign |
| **Ketu** | Spirituality, detachment, past karma |

### House Rulership

The effect depends on which houses the dasha lord rules:

```python
# Check house rulership for interpretation
dasha_lord = chart.vimshottari_dasha['current_mahadasha']
# Find which houses this planet rules
```

## CLI Usage

View dasha periods:

```bash
astroguide dashas \
  --year 1990 --month 5 --day 15 \
  --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 \
  --timezone Asia/Kolkata
```

## Dasha Analysis Tips

1. **Dasha Lord Strength**: Check the planet's strength in the birth chart
2. **House Position**: Where the dasha lord is placed matters
3. **Aspects**: Planets aspecting the dasha lord influence the period
4. **Transits**: Current transits to the dasha lord modify effects
5. **Antardasha Lord**: The sub-period lord colors the main period

## Example Analysis

```python
chart = VedicChart(birth_time, lat, lon, timezone)

# Current dasha analysis
current_dasha = chart.vimshottari_dasha
mahadasha_lord = current_dasha['current_mahadasha']
antardasha_lord = current_dasha['current_antardasha']

# Get planet details
md_planet = chart.planets[mahadasha_lord]
ad_planet = chart.planets[antardasha_lord]

print(f"Mahadasha: {mahadasha_lord} in house {md_planet.house}")
print(f"Antardasha: {antardasha_lord} in house {ad_planet.house}")
```

## Related Topics

- [Birth Charts](birth-charts.md)
- [Nakshatras](nakshatras.md)
- [Planetary Positions](planets.md)

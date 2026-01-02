# Planetary Positions

The nine planets (Navagraha) are the core of Vedic astrology. Each planet represents specific energies and influences.

## The Nine Planets

| Code | Planet | Sanskrit | Signifies |
|------|--------|----------|-----------|
| SU | Sun | Surya | Soul, father, authority, vitality |
| MO | Moon | Chandra | Mind, mother, emotions, nurturing |
| MA | Mars | Mangal | Energy, courage, siblings, property |
| ME | Mercury | Budha | Intellect, communication, commerce |
| JU | Jupiter | Guru | Wisdom, spirituality, children, fortune |
| VE | Venus | Shukra | Love, beauty, arts, luxuries |
| SA | Saturn | Shani | Discipline, karma, longevity, delays |
| RA | Rahu | Rahu | Obsession, worldly desires, illusion |
| KE | Ketu | Ketu | Spirituality, detachment, past karma |

## Accessing Planetary Data

```python
from astroguide import VedicChart

chart = VedicChart(birth_time, lat, lon, timezone)

# Access a specific planet
sun = chart.planets['SU']
print(f"Sun longitude: {sun.longitude:.2f}°")
print(f"Sun sign: {sun.sign}")
print(f"Sun house: {sun.house}")
print(f"Sun nakshatra: {sun.nakshatra.name}")

# Iterate all planets
for code, planet in chart.planets.items():
    print(f"{code}: {planet.longitude:.2f}° in {planet.nakshatra.name}")
```

## Planet Properties

Each planet object provides:

```python
planet = chart.planets['JU']  # Jupiter

# Position
planet.longitude      # Ecliptic longitude (0-360°)
planet.sign          # Zodiac sign number (1-12)
planet.house         # House placement (1-12)

# Nakshatra
planet.nakshatra.name   # Nakshatra name
planet.nakshatra.pada   # Pada (quarter) 1-4
planet.nakshatra.ruler  # Nakshatra ruler

# Dignity
planet.get_exaltation_sign()    # Exaltation sign
planet.get_debilitation_sign()  # Debilitation sign
planet.get_own_sign()           # Own sign(s)
planet.get_moolatrikona_sign()  # Moolatrikona sign
```

## Planetary Dignities

Planets have varying strengths based on their sign placement:

### Exaltation (Uchcha)

| Planet | Exalted In | Degree |
|--------|------------|--------|
| Sun | Aries | 10° |
| Moon | Taurus | 3° |
| Mars | Capricorn | 28° |
| Mercury | Virgo | 15° |
| Jupiter | Cancer | 5° |
| Venus | Pisces | 27° |
| Saturn | Libra | 20° |

### Debilitation (Neecha)

Exactly opposite to exaltation:

| Planet | Debilitated In |
|--------|----------------|
| Sun | Libra |
| Moon | Scorpio |
| Mars | Cancer |
| Mercury | Pisces |
| Jupiter | Capricorn |
| Venus | Virgo |
| Saturn | Aries |

### Own Signs (Swakshetra)

| Planet | Own Signs |
|--------|-----------|
| Sun | Leo |
| Moon | Cancer |
| Mars | Aries, Scorpio |
| Mercury | Gemini, Virgo |
| Jupiter | Sagittarius, Pisces |
| Venus | Taurus, Libra |
| Saturn | Capricorn, Aquarius |

## Planetary Strength (Shadbala)

Access the six-fold strength analysis:

```python
for planet, strength in chart.shadbala.items():
    print(f"{planet}: {strength:.2f}")
```

The six components are:
1. **Sthana Bala** - Positional strength
2. **Dig Bala** - Directional strength
3. **Kala Bala** - Temporal strength
4. **Cheshta Bala** - Motional strength
5. **Naisargika Bala** - Natural strength
6. **Drik Bala** - Aspectual strength

## Ashtakavarga

Access benefic points for each planet:

```python
for planet, points in chart.ashtakavarga.items():
    print(f"{planet}: {sum(points)} total points")
    for i, p in enumerate(points, 1):
        print(f"  House {i}: {p} points")
```

## Retrograde Planets

Retrograde motion is an important consideration:

```python
# Check if a planet is retrograde
if hasattr(planet, 'is_retrograde') and planet.is_retrograde:
    print(f"{planet.name} is retrograde")
```

!!! note "Rahu and Ketu"
    Rahu and Ketu are always retrograde in their true motion.

## Combustion

Planets too close to the Sun become combust:

| Planet | Combustion Distance |
|--------|---------------------|
| Moon | 12° |
| Mars | 17° |
| Mercury | 14° (12° if retrograde) |
| Jupiter | 11° |
| Venus | 10° (8° if retrograde) |
| Saturn | 15° |

## CLI Usage

View planetary positions from command line:

```bash
astroguide planets \
  --year 1990 --month 5 --day 15 \
  --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 \
  --timezone Asia/Kolkata
```

## Related Topics

- [Birth Charts](birth-charts.md)
- [Nakshatras](nakshatras.md)
- [Yogas](yogas.md)

# Calculations Module

AstroGuide's calculation modules provide pure functions for various astrological calculations.

## Module Overview

```
astroguide/calculations/
├── dasha.py         # Vimshottari dasha calculations
├── ashtakavarga.py  # Ashtakavarga point system
├── transits.py      # Transit calculations
├── strength.py      # Shadbala calculations
└── chakra.py        # Sarvatobhadra chakra
```

## Dasha Calculations

### calculate_vimshottari_dasha

Calculate Vimshottari dasha periods from Moon's nakshatra.

```python
from astroguide.calculations.dasha import calculate_vimshottari_dasha

dashas = calculate_vimshottari_dasha(
    moon_longitude=123.45,
    birth_date=birth_datetime
)

for dasha in dashas:
    print(f"{dasha['planet']}: {dasha['start']} to {dasha['end']}")
```

### get_current_dasha

Get the current dasha/antardasha for a given date.

```python
from astroguide.calculations.dasha import get_current_dasha

current = get_current_dasha(
    moon_longitude=123.45,
    birth_date=birth_datetime,
    target_date=datetime.now()
)

print(f"Mahadasha: {current['mahadasha']}")
print(f"Antardasha: {current['antardasha']}")
```

### Dasha Constants

```python
DASHA_YEARS = {
    'KE': 7,   # Ketu
    'VE': 20,  # Venus
    'SU': 6,   # Sun
    'MO': 10,  # Moon
    'MA': 7,   # Mars
    'RA': 18,  # Rahu
    'JU': 16,  # Jupiter
    'SA': 19,  # Saturn
    'ME': 17   # Mercury
}

DASHA_SEQUENCE = ['KE', 'VE', 'SU', 'MO', 'MA', 'RA', 'JU', 'SA', 'ME']
```

## Ashtakavarga

### calculate_ashtakavarga

Calculate benefic points for each planet across all houses.

```python
from astroguide.calculations.ashtakavarga import calculate_ashtakavarga

# Pass planet positions as dictionary
positions = {
    'SU': 54.25,
    'MO': 123.45,
    'MA': 89.32,
    # ... other planets
}

ashtakavarga = calculate_ashtakavarga(positions)

for planet, points in ashtakavarga.items():
    print(f"{planet}: {sum(points)} total ({points})")
```

### Sarvashtakavarga

Get total points for each house.

```python
from astroguide.calculations.ashtakavarga import calculate_sarvashtakavarga

sarva = calculate_sarvashtakavarga(ashtakavarga)
for house, points in enumerate(sarva, 1):
    print(f"House {house}: {points} points")
```

## Planetary Strength (Shadbala)

### calculate_shadbala

Calculate the six-fold strength of planets.

```python
from astroguide.calculations.strength import calculate_shadbala

shadbala = calculate_shadbala(
    planets=chart.planets,
    houses=chart.houses,
    birth_time=birth_datetime
)

for planet, strength in shadbala.items():
    print(f"{planet}: {strength:.2f} rupas")
```

### Shadbala Components

1. **Sthana Bala** - Positional strength
2. **Dig Bala** - Directional strength
3. **Kala Bala** - Temporal strength
4. **Cheshta Bala** - Motional strength
5. **Naisargika Bala** - Natural strength
6. **Drik Bala** - Aspectual strength

```python
from astroguide.calculations.strength import (
    calculate_sthana_bala,
    calculate_dig_bala,
    calculate_kala_bala,
    calculate_cheshta_bala
)
```

## Transit Calculations

### calculate_transits

Calculate current planetary transits.

```python
from astroguide.calculations.transits import calculate_transits

transits = calculate_transits(
    target_date=datetime.now(),
    latitude=28.6139,
    longitude=77.2090
)

for planet, data in transits.items():
    print(f"{planet}: {data['longitude']:.2f}° in {data['sign']}")
```

### analyze_transit_effects

Analyze transit effects on natal chart.

```python
from astroguide.calculations.transits import analyze_transit_effects

effects = analyze_transit_effects(
    natal_chart=chart,
    transit_date=datetime.now()
)

for effect in effects:
    print(f"{effect['planet']}: {effect['description']}")
```

## Sarvatobhadra Chakra

### calculate_chakra

Calculate Sarvatobhadra chakra positions.

```python
from astroguide.calculations.chakra import calculate_sarvatobhadra

chakra = calculate_sarvatobhadra(chart)

# Access chakra positions
print(f"Benefic positions: {chakra['benefic']}")
print(f"Malefic positions: {chakra['malefic']}")
```

## Utility Functions

### Coordinate Conversion

```python
from astroguide.calculations.utils import (
    longitude_to_sign,
    longitude_to_nakshatra,
    dms_to_decimal
)

# Longitude to sign (1-12)
sign = longitude_to_sign(54.25)  # Returns 2 (Taurus)

# Longitude to nakshatra index (0-26)
nakshatra_idx = longitude_to_nakshatra(54.25)  # Returns 3 (Rohini)

# Degrees, minutes, seconds to decimal
decimal = dms_to_decimal(28, 36, 50)  # Returns 28.6139
```

### Julian Day Calculations

```python
from astroguide.calculations.utils import (
    datetime_to_julian,
    julian_to_datetime
)

# Convert datetime to Julian Day
jd = datetime_to_julian(birth_datetime)

# Convert back
dt = julian_to_datetime(jd)
```

## Error Handling

Calculation functions raise standard exceptions:

```python
from astroguide.calculations.dasha import calculate_vimshottari_dasha

try:
    dashas = calculate_vimshottari_dasha(moon_longitude, birth_date)
except ValueError as e:
    print(f"Invalid input: {e}")
except RuntimeError as e:
    print(f"Calculation error: {e}")
```

## Performance

- Dasha calculation: ~5ms
- Ashtakavarga: ~10ms
- Shadbala: ~20ms
- Transit analysis: ~15ms

## See Also

- [VedicChart Class](vedic-chart.md)
- [Dasha System Guide](../user-guide/dashas.md)
- [Planetary Positions](../user-guide/planets.md)

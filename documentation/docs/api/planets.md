# Planet Class

The `Planet` class represents a celestial body with its position and astrological properties.

## Access

Planets are accessed through a `VedicChart` object:

```python
from astralmath import VedicChart

chart = VedicChart(birth_time, lat, lon, timezone)

# Access a specific planet
sun = chart.planets['SU']
moon = chart.planets['MO']
```

## Properties

### name

```python
name: str
```

Planet identifier code.

```python
print(planet.name)  # 'SU', 'MO', 'MA', etc.
```

### longitude

```python
longitude: float
```

Ecliptic longitude in degrees (0-360).

```python
print(f"Sun longitude: {sun.longitude:.2f}°")
# Output: Sun longitude: 54.25°
```

### sign

```python
sign: int
```

Zodiac sign number (1-12).

```python
print(f"Sun is in sign {sun.sign}")
# Output: Sun is in sign 2

# Sign mapping
SIGNS = {
    1: 'Aries', 2: 'Taurus', 3: 'Gemini', 4: 'Cancer',
    5: 'Leo', 6: 'Virgo', 7: 'Libra', 8: 'Scorpio',
    9: 'Sagittarius', 10: 'Capricorn', 11: 'Aquarius', 12: 'Pisces'
}
print(f"Sun is in {SIGNS[sun.sign]}")
```

### house

```python
house: int
```

House placement (1-12).

```python
print(f"Sun is in house {sun.house}")
```

### nakshatra

```python
nakshatra: Nakshatra
```

Nakshatra object for this planet.

```python
print(f"Moon nakshatra: {moon.nakshatra.name}")
print(f"Moon pada: {moon.nakshatra.pada}")
print(f"Nakshatra lord: {moon.nakshatra.ruler}")
```

## Methods

### get_exaltation_sign()

```python
get_exaltation_sign() -> int
```

Returns the sign number where this planet is exalted.

```python
sun = chart.planets['SU']
print(f"Sun exalted in sign {sun.get_exaltation_sign()}")  # 1 (Aries)
```

**Exaltation Signs:**

| Planet | Exalted In | Sign # |
|--------|------------|--------|
| Sun | Aries | 1 |
| Moon | Taurus | 2 |
| Mars | Capricorn | 10 |
| Mercury | Virgo | 6 |
| Jupiter | Cancer | 4 |
| Venus | Pisces | 12 |
| Saturn | Libra | 7 |

### get_debilitation_sign()

```python
get_debilitation_sign() -> int
```

Returns the sign number where this planet is debilitated.

```python
sun = chart.planets['SU']
print(f"Sun debilitated in sign {sun.get_debilitation_sign()}")  # 7 (Libra)
```

### get_own_sign()

```python
get_own_sign() -> Union[int, List[int]]
```

Returns the sign(s) owned by this planet.

```python
mars = chart.planets['MA']
print(f"Mars owns signs: {mars.get_own_sign()}")  # [1, 8]
```

**Owned Signs:**

| Planet | Owns |
|--------|------|
| Sun | Leo (5) |
| Moon | Cancer (4) |
| Mars | Aries (1), Scorpio (8) |
| Mercury | Gemini (3), Virgo (6) |
| Jupiter | Sagittarius (9), Pisces (12) |
| Venus | Taurus (2), Libra (7) |
| Saturn | Capricorn (10), Aquarius (11) |

### get_moolatrikona_sign()

```python
get_moolatrikona_sign() -> int
```

Returns the moolatrikona sign for this planet.

```python
jupiter = chart.planets['JU']
print(f"Jupiter moolatrikona: {jupiter.get_moolatrikona_sign()}")  # 9
```

**Moolatrikona Signs:**

| Planet | Moolatrikona |
|--------|--------------|
| Sun | Leo 0-20° |
| Moon | Taurus 4-30° |
| Mars | Aries 0-12° |
| Mercury | Virgo 16-20° |
| Jupiter | Sagittarius 0-10° |
| Venus | Libra 0-15° |
| Saturn | Aquarius 0-20° |

## Checking Planet Dignity

```python
def check_dignity(planet):
    """Determine planet's dignity in current sign."""
    current_sign = planet.sign

    if current_sign == planet.get_exaltation_sign():
        return "Exalted"
    elif current_sign == planet.get_debilitation_sign():
        return "Debilitated"
    elif current_sign in (planet.get_own_sign() if isinstance(planet.get_own_sign(), list)
                          else [planet.get_own_sign()]):
        return "Own Sign"
    elif current_sign == planet.get_moolatrikona_sign():
        return "Moolatrikona"
    else:
        return "Neutral"

# Usage
for code, planet in chart.planets.items():
    dignity = check_dignity(planet)
    print(f"{code}: {dignity}")
```

## Planet Relationships

### Natural Relationships

```python
NATURAL_FRIENDS = {
    'SU': ['MO', 'MA', 'JU'],
    'MO': ['SU', 'ME'],
    'MA': ['SU', 'MO', 'JU'],
    'ME': ['SU', 'VE'],
    'JU': ['SU', 'MO', 'MA'],
    'VE': ['ME', 'SA'],
    'SA': ['ME', 'VE'],
}

NATURAL_ENEMIES = {
    'SU': ['VE', 'SA'],
    'MO': [],
    'MA': ['ME'],
    'ME': ['MO'],
    'JU': ['ME', 'VE'],
    'VE': ['SU', 'MO'],
    'SA': ['SU', 'MO', 'MA'],
}
```

## Example: Complete Planet Analysis

```python
from astralmath import VedicChart

chart = VedicChart(birth_time, lat, lon, timezone)

print("=== PLANETARY ANALYSIS ===\n")

for code, planet in chart.planets.items():
    print(f"{code} ({planet.name})")
    print(f"  Position: {planet.longitude:.2f}°")
    print(f"  Sign: {planet.sign}")
    print(f"  House: {planet.house}")
    print(f"  Nakshatra: {planet.nakshatra.name}")
    print(f"  Pada: {planet.nakshatra.pada}")

    # Check dignity
    if planet.sign == planet.get_exaltation_sign():
        print("  Status: EXALTED")
    elif planet.sign == planet.get_debilitation_sign():
        print("  Status: DEBILITATED")

    print()
```

## See Also

- [VedicChart Class](vedic-chart.md)
- [House Class](houses.md)
- [Planetary Positions Guide](../user-guide/planets.md)

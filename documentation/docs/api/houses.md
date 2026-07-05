# House Class

The `House` class represents a house (bhava) in the birth chart.

## Access

Houses are accessed through a `VedicChart` object:

```python
from astralmath import VedicChart

chart = VedicChart(birth_time, lat, lon, timezone)

# Access houses (0-indexed)
first_house = chart.houses[0]   # 1st house
seventh_house = chart.houses[6]  # 7th house

# Iterate all houses
for house in chart.houses:
    print(f"House {house.number}")
```

## Properties

### number

```python
number: int
```

House number (1-12).

```python
print(house.number)  # 1, 2, 3, ... 12
```

### longitude

```python
longitude: float
```

House cusp longitude in degrees (0-360).

```python
print(f"House {house.number} cusp: {house.longitude:.2f}°")
```

### sign

```python
sign: int
```

Zodiac sign on the house cusp (1-12).

```python
SIGNS = {
    1: 'Aries', 2: 'Taurus', 3: 'Gemini', 4: 'Cancer',
    5: 'Leo', 6: 'Virgo', 7: 'Libra', 8: 'Scorpio',
    9: 'Sagittarius', 10: 'Capricorn', 11: 'Aquarius', 12: 'Pisces'
}

print(f"1st house sign: {SIGNS[first_house.sign]}")
```

### planets

```python
planets: List[Planet]
```

List of planets located in this house.

```python
for house in chart.houses:
    if house.planets:
        planet_names = [p.name for p in house.planets]
        print(f"House {house.number}: {', '.join(planet_names)}")
```

## House Significations

| House | Name | Signifies |
|-------|------|-----------|
| 1 | Lagna | Self, body, personality, appearance |
| 2 | Dhana | Wealth, family, speech, food |
| 3 | Sahaja | Siblings, courage, communication, short travels |
| 4 | Sukha | Mother, home, vehicles, happiness, education |
| 5 | Putra | Children, creativity, intelligence, romance |
| 6 | Ari | Enemies, disease, debts, service, maternal uncle |
| 7 | Yuvati | Spouse, partnerships, business, public |
| 8 | Randhra | Longevity, transformation, inheritance, occult |
| 9 | Dharma | Father, fortune, religion, higher learning |
| 10 | Karma | Career, status, authority, government |
| 11 | Labha | Gains, friends, elder siblings, aspirations |
| 12 | Vyaya | Losses, expenses, foreign, liberation, bed pleasures |

## House Classifications

### Kendras (Quadrants)

Houses 1, 4, 7, 10 - Angular houses, most powerful.

```python
kendras = [chart.houses[i] for i in [0, 3, 6, 9]]
```

### Trikonas (Trines)

Houses 1, 5, 9 - Most auspicious houses.

```python
trikonas = [chart.houses[i] for i in [0, 4, 8]]
```

### Dusthanas (Malefic Houses)

Houses 6, 8, 12 - Challenging houses.

```python
dusthanas = [chart.houses[i] for i in [5, 7, 11]]
```

### Upachaya (Growth Houses)

Houses 3, 6, 10, 11 - Improve over time.

```python
upachayas = [chart.houses[i] for i in [2, 5, 9, 10]]
```

## Finding House Lord

```python
# Sign rulers
SIGN_RULERS = {
    1: 'MA', 2: 'VE', 3: 'ME', 4: 'MO',
    5: 'SU', 6: 'ME', 7: 'VE', 8: 'MA',
    9: 'JU', 10: 'SA', 11: 'SA', 12: 'JU'
}

def get_house_lord(house):
    """Get the ruling planet of a house."""
    return SIGN_RULERS[house.sign]

# Usage
first_house = chart.houses[0]
lord = get_house_lord(first_house)
print(f"1st house lord: {lord}")
```

## Example: House Analysis

```python
from astralmath import VedicChart

chart = VedicChart(birth_time, lat, lon, timezone)

SIGNS = {
    1: 'Aries', 2: 'Taurus', 3: 'Gemini', 4: 'Cancer',
    5: 'Leo', 6: 'Virgo', 7: 'Libra', 8: 'Scorpio',
    9: 'Sagittarius', 10: 'Capricorn', 11: 'Aquarius', 12: 'Pisces'
}

SIGN_RULERS = {
    1: 'MA', 2: 'VE', 3: 'ME', 4: 'MO',
    5: 'SU', 6: 'ME', 7: 'VE', 8: 'MA',
    9: 'JU', 10: 'SA', 11: 'SA', 12: 'JU'
}

print("=== HOUSE ANALYSIS ===\n")

for house in chart.houses:
    sign_name = SIGNS[house.sign]
    lord = SIGN_RULERS[house.sign]
    planets_in = [p.name for p in house.planets] if house.planets else ['Empty']

    print(f"House {house.number:2d}: {sign_name:12s} | Lord: {lord} | Planets: {', '.join(planets_in)}")
```

## Example: Finding Kendra Lords

```python
def get_kendra_lords(chart):
    """Get lords of kendras (1, 4, 7, 10)."""
    kendra_indices = [0, 3, 6, 9]
    lords = []

    for idx in kendra_indices:
        house = chart.houses[idx]
        lord = SIGN_RULERS[house.sign]
        lords.append((house.number, lord))

    return lords

# Usage
kendra_lords = get_kendra_lords(chart)
for house_num, lord in kendra_lords:
    print(f"House {house_num} lord: {lord}")
```

## Example: Planets in Dusthanas

```python
def planets_in_dusthanas(chart):
    """Find planets in 6, 8, 12 houses."""
    dusthana_indices = [5, 7, 11]  # 6th, 8th, 12th (0-indexed)
    planets = []

    for idx in dusthana_indices:
        house = chart.houses[idx]
        for planet in house.planets:
            planets.append((planet.name, house.number))

    return planets

# Usage
dusthana_planets = planets_in_dusthanas(chart)
for planet, house in dusthana_planets:
    print(f"{planet} in {house}th house")
```

## See Also

- [VedicChart Class](vedic-chart.md)
- [Planet Class](planets.md)
- [Birth Charts Guide](../user-guide/birth-charts.md)

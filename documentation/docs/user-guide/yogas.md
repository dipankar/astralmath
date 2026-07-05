# Yogas

Yogas are specific planetary combinations that indicate special life circumstances, talents, or events. AstralMath detects multiple yoga types in birth charts.

## Understanding Yogas

A yoga forms when planets occupy specific positions relative to each other, the houses, or signs. Yogas can be:

- **Benefic (Shubha)**: Indicating positive outcomes
- **Malefic (Ashubha)**: Indicating challenges
- **Mixed**: Effects depend on other factors

## Accessing Yogas

```python
from astralmath import VedicChart

chart = VedicChart(birth_time, lat, lon, timezone)

# Get all detected yogas
for yoga in chart.yogas:
    print(f"Yoga: {yoga.name}")
    print(f"  Type: {yoga.type}")
    print(f"  Description: {yoga.description}")
    print(f"  Planets involved: {yoga.planets}")
    print()
```

## Raja Yogas

Raja Yogas indicate power, authority, and success. They form when lords of quadrants (kendras: 1, 4, 7, 10) combine with lords of trines (trikonas: 1, 5, 9).

### Common Raja Yogas

| Yoga | Formation | Effect |
|------|-----------|--------|
| **Dharma-Karmadhipati** | 9th and 10th lords combine | Fame, authority, success |
| **Lakshmi Yoga** | 9th lord strong in kendra/trikona | Wealth and fortune |
| **Gajakesari** | Jupiter in kendra from Moon | Wisdom, fame, success |
| **Chandra-Mangala** | Moon-Mars conjunction | Wealth through effort |

```python
# Check for Raja Yogas
raja_yogas = [y for y in chart.yogas if 'raja' in y.type.lower()]
for yoga in raja_yogas:
    print(f"{yoga.name}: {yoga.description}")
```

## Dhana Yogas (Wealth)

Dhana Yogas indicate wealth accumulation:

| Yoga | Formation | Effect |
|------|-----------|--------|
| **Dhana Yoga** | 2nd and 11th lords connected | Wealth accumulation |
| **Lakshmi Yoga** | Venus in own/exalted in kendra | Luxury and wealth |
| **Maha Dhana** | Multiple wealth indicators | Great wealth |

## Pancha Mahapurusha Yogas

Five great yogas formed when planets are in own or exalted sign in a kendra:

| Yoga | Planet | Sign | Effect |
|------|--------|------|--------|
| **Ruchaka** | Mars | Aries, Scorpio, Capricorn | Courage, leadership |
| **Bhadra** | Mercury | Gemini, Virgo | Intelligence, communication |
| **Hamsa** | Jupiter | Sagittarius, Pisces, Cancer | Wisdom, spirituality |
| **Malavya** | Venus | Taurus, Libra, Pisces | Beauty, luxury, arts |
| **Shasha** | Saturn | Capricorn, Aquarius, Libra | Authority, discipline |

```python
# Check for Pancha Mahapurusha Yogas
mahapurusha = ['ruchaka', 'bhadra', 'hamsa', 'malavya', 'shasha']
for yoga in chart.yogas:
    if yoga.name.lower() in mahapurusha:
        print(f"Mahapurusha Yoga found: {yoga.name}")
```

## Chandra (Moon) Yogas

Yogas formed relative to the Moon:

| Yoga | Formation | Effect |
|------|-----------|--------|
| **Sunafa** | Planet in 2nd from Moon | Self-made wealth |
| **Anafa** | Planet in 12th from Moon | Good nature, comfort |
| **Durudhura** | Planets in 2nd and 12th from Moon | Wealth, vehicles |
| **Kemadruma** | No planets in 2nd/12th from Moon | Struggles (needs mitigation) |
| **Gajakesari** | Jupiter in kendra from Moon | Success, wisdom |

## Budha-Aditya Yoga

Sun-Mercury conjunction (common, as Mercury is never far from Sun):

```python
sun = chart.planets['SU']
mercury = chart.planets['ME']

# Check if within conjunction distance
if abs(sun.longitude - mercury.longitude) < 15:
    print("Budha-Aditya Yoga present")
    # Strong if Mercury is not combust (>14° from Sun)
```

**Effect**: Intelligence, communication skills, learning ability

## Neecha Bhanga Raja Yoga

Cancellation of debilitation, actually becoming powerful:

Conditions:
1. Debilitated planet's dispositor is in kendra
2. Planet exalted in the debilitation sign is in kendra
3. Debilitated planet aspects its exaltation sign lord

## Viparita Raja Yogas

Lords of dusthana houses (6, 8, 12) in each other's houses:

| Yoga | Lords Involved | Effect |
|------|----------------|--------|
| **Harsha** | 6th lord in 6, 8, or 12 | Overcoming enemies |
| **Sarala** | 8th lord in 6, 8, or 12 | Longevity, courage |
| **Vimala** | 12th lord in 6, 8, or 12 | Spiritual gains, liberation |

## Challenging Yogas

Not all yogas are beneficial:

| Yoga | Formation | Effect |
|------|-----------|--------|
| **Kala Sarpa** | All planets between Rahu-Ketu | Karmic challenges |
| **Grahan** | Sun/Moon with Rahu/Ketu | Eclipse effects |
| **Kemadruma** | No planets around Moon | Poverty (needs examination) |
| **Daridra** | 11th lord in 6, 8, or 12 | Financial struggles |

## Yoga Strength

Yoga effects depend on:

1. **Dignity of planets**: Exalted, own sign, debilitated
2. **House placement**: Kendras stronger than dusthanas
3. **Aspects**: Benefic vs malefic influences
4. **Dasha period**: Yoga activates during involved planet's dasha

## Yoga Report

Generate a comprehensive yoga report:

```python
chart = VedicChart(birth_time, lat, lon, timezone)

print("=== YOGA ANALYSIS ===\n")

# Group by type
benefic = [y for y in chart.yogas if 'raja' in y.type or 'dhana' in y.type]
other = [y for y in chart.yogas if y not in benefic]

print("Benefic Yogas:")
for yoga in benefic:
    print(f"  • {yoga.name}: {yoga.description}")

print("\nOther Yogas:")
for yoga in other:
    print(f"  • {yoga.name}: {yoga.description}")
```

## Related Topics

- [Birth Charts](birth-charts.md)
- [Planetary Positions](planets.md)
- [Dasha System](dashas.md)

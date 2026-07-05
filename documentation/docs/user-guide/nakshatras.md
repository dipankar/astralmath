# Nakshatras

Nakshatras are the 27 lunar mansions in Vedic astrology. Each nakshatra spans 13°20' of the zodiac and provides deeper personality insights than signs alone.

## The 27 Nakshatras

| # | Name | Degrees | Ruler | Quality |
|---|------|---------|-------|---------|
| 1 | Ashwini | 0° - 13°20' Aries | Ketu | Swift, healing |
| 2 | Bharani | 13°20' - 26°40' Aries | Venus | Restraint, morality |
| 3 | Krittika | 26°40' Aries - 10° Taurus | Sun | Sharp, purifying |
| 4 | Rohini | 10° - 23°20' Taurus | Moon | Growth, creativity |
| 5 | Mrigashira | 23°20' Taurus - 6°40' Gemini | Mars | Searching, curious |
| 6 | Ardra | 6°40' - 20° Gemini | Rahu | Storm, destruction |
| 7 | Punarvasu | 20° Gemini - 3°20' Cancer | Jupiter | Renewal, return |
| 8 | Pushya | 3°20' - 16°40' Cancer | Saturn | Nourishing, auspicious |
| 9 | Ashlesha | 16°40' - 30° Cancer | Mercury | Clinging, mystical |
| 10 | Magha | 0° - 13°20' Leo | Ketu | Royal, ancestral |
| 11 | Purva Phalguni | 13°20' - 26°40' Leo | Venus | Creative, pleasure |
| 12 | Uttara Phalguni | 26°40' Leo - 10° Virgo | Sun | Friendship, contracts |
| 13 | Hasta | 10° - 23°20' Virgo | Moon | Skill, craftsmanship |
| 14 | Chitra | 23°20' Virgo - 6°40' Libra | Mars | Brilliant, creative |
| 15 | Swati | 6°40' - 20° Libra | Rahu | Independent, flexible |
| 16 | Vishakha | 20° Libra - 3°20' Scorpio | Jupiter | Determined, focused |
| 17 | Anuradha | 3°20' - 16°40' Scorpio | Saturn | Devotion, friendship |
| 18 | Jyeshtha | 16°40' - 30° Scorpio | Mercury | Chief, protective |
| 19 | Mula | 0° - 13°20' Sagittarius | Ketu | Root, investigation |
| 20 | Purva Ashadha | 13°20' - 26°40' Sagittarius | Venus | Invincible, water |
| 21 | Uttara Ashadha | 26°40' Sag - 10° Capricorn | Sun | Universal, final victory |
| 22 | Shravana | 10° - 23°20' Capricorn | Moon | Listening, learning |
| 23 | Dhanishta | 23°20' Cap - 6°40' Aquarius | Mars | Wealth, music |
| 24 | Shatabhisha | 6°40' - 20° Aquarius | Rahu | Healing, secretive |
| 25 | Purva Bhadrapada | 20° Aquarius - 3°20' Pisces | Jupiter | Intense, scorching |
| 26 | Uttara Bhadrapada | 3°20' - 16°40' Pisces | Saturn | Depths, wisdom |
| 27 | Revati | 16°40' - 30° Pisces | Mercury | Wealth, journey's end |

## Accessing Nakshatra Data

```python
from astralmath import VedicChart

chart = VedicChart(birth_time, lat, lon, timezone)

# Get Moon's nakshatra (most important)
moon = chart.planets['MO']
print(f"Moon Nakshatra: {moon.nakshatra.name}")
print(f"Pada: {moon.nakshatra.pada}")
print(f"Ruler: {moon.nakshatra.ruler}")

# Get nakshatra for any planet
for code, planet in chart.planets.items():
    print(f"{code} in {planet.nakshatra.name}, Pada {planet.nakshatra.pada}")
```

## Nakshatra Properties

Each nakshatra object provides:

```python
nakshatra = chart.planets['MO'].nakshatra

nakshatra.name      # Nakshatra name
nakshatra.index     # Index (0-26)
nakshatra.ruler     # Ruling planet code
nakshatra.pada      # Pada (1-4)
nakshatra.quality   # Basic quality/nature
```

## Padas (Quarters)

Each nakshatra is divided into 4 padas of 3°20' each:

| Pada | Navamsa Sign | Quality |
|------|--------------|---------|
| 1 | Fire signs | Initiative |
| 2 | Earth signs | Material |
| 3 | Air signs | Communication |
| 4 | Water signs | Emotional |

```python
# Calculate pada
moon_longitude = chart.planets['MO'].longitude
nakshatra_start = (moon.nakshatra.index * 13.333333)
degrees_in_nakshatra = moon_longitude - nakshatra_start
pada = int(degrees_in_nakshatra / 3.333333) + 1
```

## Nakshatra Groups

### By Element (Gana)

| Gana | Nature | Nakshatras |
|------|--------|------------|
| Deva | Divine | Ashwini, Mrigashira, Punarvasu, Pushya, Hasta, Swati, Anuradha, Shravana, Revati |
| Manushya | Human | Bharani, Rohini, Ardra, Purva Phalguni, Uttara Phalguni, Purva Ashadha, Uttara Ashadha, Purva Bhadrapada, Uttara Bhadrapada |
| Rakshasa | Demonic | Krittika, Ashlesha, Magha, Chitra, Vishakha, Jyeshtha, Mula, Dhanishta, Shatabhisha |

### By Animal

Each nakshatra has an animal symbol used in compatibility:

```python
NAKSHATRA_ANIMALS = {
    "Ashwini": "Horse",
    "Bharani": "Elephant",
    "Krittika": "Goat",
    "Rohini": "Snake",
    "Mrigashira": "Snake",
    # ... etc
}
```

## Moon Nakshatra Significance

The Moon's nakshatra (Janma Nakshatra) is especially important:

- Determines the starting point for Vimshottari Dasha
- Influences personality and emotional nature
- Used in compatibility analysis (Guna Milan)
- Important for muhurta (electional astrology)

```python
# Get birth nakshatra
moon_nakshatra = chart.planets['MO'].nakshatra
print(f"Your birth star is {moon_nakshatra.name}")
print(f"Nakshatra lord: {moon_nakshatra.ruler}")
```

## Nakshatra Compatibility

Nakshatras are crucial in compatibility analysis:

```python
from astralmath import calculate_compatibility

compatibility = calculate_compatibility(chart1, chart2)

# Nakshatra-based scores
print(f"Nadi: {compatibility['detailed_scores']['nadi']}/8")
print(f"Yoni: {compatibility['detailed_scores']['yoni']}/4")
print(f"Gana: {compatibility['detailed_scores']['gana']}/6")
```

## Tarabala (Star Strength)

Calculate relationship between Moon's nakshatra and transit Moon:

| Count | Tara | Effect |
|-------|------|--------|
| 1, 10, 19 | Janma | Mixed |
| 2, 11, 20 | Sampat | Wealth |
| 3, 12, 21 | Vipat | Danger |
| 4, 13, 22 | Kshema | Prosperity |
| 5, 14, 23 | Pratyak | Obstacles |
| 6, 15, 24 | Sadhana | Success |
| 7, 16, 25 | Vadha | Danger |
| 8, 17, 26 | Mitra | Friend |
| 9, 18, 27 | Atimitra | Best friend |

## Related Topics

- [Birth Charts](birth-charts.md)
- [Planetary Positions](planets.md)
- [Dasha System](dashas.md)
- [Compatibility](compatibility.md)

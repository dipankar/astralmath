# AstralMath Astrology Calculations Documentation

## Overview

AstralMath implements a comprehensive Vedic astrology calculation system using the Swiss Ephemeris for astronomical accuracy. This document details all astrological calculations, formulas, and interpretations used in the system.

## Core Astronomical Calculations

### Ayanamsa Calculation
- **Method**: Lahiri Ayanamsa (standard in Vedic astrology)
- **Formula**: Uses Swiss Ephemeris `swe.get_ayanamsa(julian_day)` with SIDM_LAHIRI mode
- **Purpose**: Accounts for precession of equinoxes to convert tropical to sidereal positions

### Julian Day Conversion
- **Formula**: `swe.julday(year, month, day, hour + minute/60.0 + second/3600.0)`
- **Purpose**: Converts Gregorian calendar dates to astronomical Julian day numbers for precise calculations

### Planetary Positions
- **Source**: Swiss Ephemeris planetary calculations
- **Coordinates**: Geocentric sidereal longitude (adjusted for ayanamsa)
- **Planets**: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu (North Node), Ketu (South Node)

## Zodiac Sign Calculations

### Sign Determination
- **Formula**: `sign = int(longitude / 30) + 1`
- **Range**: 1-12 (Aries=1, Taurus=2, ..., Pisces=12)
- **Each sign**: 30 degrees of the zodiac

### Sign Names
```
1. Aries (Mesha)      7. Libra (Tula)
2. Taurus (Vrishabha) 8. Scorpio (Vrischika)
3. Gemini (Mithuna)   9. Sagittarius (Dhanus)
4. Cancer (Karka)     10. Capricorn (Makara)
5. Leo (Simha)        11. Aquarius (Kumbha)
6. Virgo (Kanya)      12. Pisces (Meena)
```

## House System

### House Calculation
- **System**: Placidus house system
- **Calculation**: Based on local sidereal time and geographic coordinates
- **Purpose**: Determines which life areas planets influence

### House Significations
```
1st House: Self, personality, physical body
2nd House: Wealth, family, speech
3rd House: Siblings, courage, communication
4th House: Mother, home, emotions
5th House: Children, creativity, romance
6th House: Health, debts, enemies
7th House: Spouse, partnerships, business
8th House: Longevity, obstacles, hidden things
9th House: Fortune, higher education, spirituality
10th House: Career, status, authority
11th House: Income, friendships, aspirations
12th House: Losses, expenses, spiritual liberation
```

## Nakshatra System

### Nakshatra Calculation
- **Total**: 27 Nakshatras dividing the 360° zodiac
- **Each Nakshatra**: 13°20' (360°/27)
- **Formula**: `nakshatra_index = int(longitude / (360/27))`

### Pada Calculation
- **Each Nakshatra**: Divided into 4 Padas
- **Each Pada**: 3°20' (13°20'/4)
- **Formula**: `pada = int((longitude % (360/27)) / (360/108)) + 1`

### Nakshatra List
```
1. Ashwini        15. Swati
2. Bharani        16. Vishakha
3. Krittika       17. Anuradha
4. Rohini         18. Jyeshtha
5. Mrigashira     19. Mula
6. Ardra          20. Purva Ashadha
7. Punarvasu      21. Uttara Ashadha
8. Pushya         22. Shravana
9. Ashlesha       23. Dhanishta
10. Magha         24. Shatabhisha
11. Purva Phalguni 25. Purva Bhadrapada
12. Uttara Phalguni 26. Uttara Bhadrapada
13. Hasta         27. Revati
14. Chitra
```

### Nakshatra Rulers (Cyclical Pattern)
```
Ketu, Venus, Sun, Moon, Mars, Rahu, Jupiter, Saturn, Mercury
(Pattern repeats every 9 nakshatras)
```

## Planetary Dignities

### Exaltation Signs
```
Sun: Aries (1)        Saturn: Libra (7)
Moon: Taurus (2)      Rahu: Gemini (3)
Mars: Capricorn (10)  Ketu: Sagittarius (9)
Mercury: Virgo (6)
Jupiter: Cancer (4)
Venus: Pisces (12)
```

### Debilitation Signs (Opposite to Exaltation)
```
Sun: Libra (7)        Saturn: Aries (1)
Moon: Scorpio (8)     Rahu: Sagittarius (9)
Mars: Cancer (4)      Ketu: Gemini (3)
Mercury: Pisces (12)
Jupiter: Capricorn (10)
Venus: Virgo (6)
```

### Own Signs (Rulership)
```
Sun: Leo (5)
Moon: Cancer (4)
Mars: Aries (1), Scorpio (8)
Mercury: Gemini (3), Virgo (6)
Jupiter: Sagittarius (9), Pisces (12)
Venus: Taurus (2), Libra (7)
Saturn: Capricorn (10), Aquarius (11)
```

### Moolatrikona Signs
```
Sun: Leo (5)          Saturn: Aquarius (11)
Moon: Taurus (2)      Rahu: Aquarius (11)
Mars: Aries (1)       Ketu: Scorpio (8)
Mercury: Virgo (6)
Jupiter: Sagittarius (9)
Venus: Libra (7)
```

## Aspect Calculations

### Standard Aspects
- **Conjunction**: 0° ± 10°
- **Opposition**: 180° ± 10°
- **Square**: 90° ± 10°
- **Trine**: 120° ± 10°

### Calculation Method
```python
diff = abs(planet1.longitude - planet2.longitude)
diff = min(diff, 360 - diff)  # Take shorter arc
```

### Special Aspects (Mars, Jupiter, Saturn)
- **Mars**: 4th, 7th, 8th houses from its position
- **Jupiter**: 5th, 7th, 9th houses from its position
- **Saturn**: 3rd, 7th, 10th houses from its position

## Dasha System (Vimshottari)

### Dasha Periods (in years)
```
Ketu: 7 years      Jupiter: 16 years
Venus: 20 years    Saturn: 19 years
Sun: 6 years       Mercury: 17 years
Moon: 10 years
Mars: 7 years
Rahu: 18 years
Total cycle: 120 years
```

### Starting Dasha Calculation
- **Based on**: Moon's Nakshatra at birth
- **Formula**: `start_dasha = int(moon_longitude / (360/27) * 9)`
- **Remaining Period**: Calculated based on Moon's position within the Nakshatra

## Yoga Calculations

### Gajakesari Yoga
- **Condition**: Jupiter and Moon in angular houses (1st, 4th, 7th, 10th) from each other
- **Effect**: Wisdom, good fortune, success

### Budha-Aditya Yoga
- **Condition**: Mercury within 30° of Sun
- **Effect**: Enhanced intelligence, communication skills

### Dharma-Karmadhipati Yoga
- **Condition**: Lords of 1st, 9th, and 10th houses in mutual angular positions
- **Effect**: Success in career and spiritual pursuits

### Panch Mahapurusha Yogas
- **Mars (Ruchaka)**: Mars in own/exaltation sign in angular house
- **Mercury (Bhadra)**: Mercury in own/exaltation sign in angular house
- **Jupiter (Hamsa)**: Jupiter in own/exaltation sign in angular house
- **Venus (Malavya)**: Venus in own/exaltation sign in angular house
- **Saturn (Sasha)**: Saturn in own/exaltation sign in angular house

## Shadbala (Six-fold Strength)

### Components
1. **Sthana Bala**: Positional strength
2. **Dik Bala**: Directional strength
3. **Kala Bala**: Temporal strength
4. **Chesta Bala**: Motional strength
5. **Naisargika Bala**: Natural strength
6. **Drig Bala**: Aspectual strength

### Simplified Calculation (Current Implementation)
```
Moolatrikona sign: 30 points
Exaltation sign: 20 points
Own sign: 15 points
Debilitation sign: 5 points
Other signs: 10 points
```

## Ashtakavarga System

### Concept
- **Calculation**: Benefic points for each planet in each sign
- **Sources**: All planets contribute points to each sign
- **Purpose**: Determines strength of planets in different signs and houses

### Sarvatobhadra Chakra
- **Structure**: 5x5 grid mapping Nakshatras to planets
- **Purpose**: Transit analysis and timing of events
- **Application**: Vedanga Jyotisha traditional calendar system

## Jaimini Astrology Features

### Karakamsha
- **Definition**: Navamsa sign occupied by Atmakaraka (planet with highest longitude)
- **Significance**: Indicates soul's desires and spiritual path

### Char Karakas (Movable Significators)
```
1. Atmakaraka: Highest longitude (Self)
2. Amatyakaraka: Second highest (Career/Minister)
3. Bhratrikaraka: Third highest (Siblings)
4. Matrikaraka: Fourth highest (Mother)
5. Putrakaraka: Fifth highest (Children)
6. Gnatikaraka: Sixth highest (Enemies/Diseases)
7. Darakaraka: Seventh highest (Spouse)
```

### Jaimini Aspects
- **Cardinal Signs** (1,4,7,10): Aspect each other
- **Fixed Signs** (2,5,8,11): Aspect each other
- **Dual Signs** (3,6,9,12): Aspect each other

## Transit Calculations

### Current Planetary Positions
- **Real-time**: Updated planetary positions for current date
- **Comparison**: Against natal chart positions
- **Significance**: Timing of events and influences

### Transit Interpretation
- **Benefic Transits**: Jupiter, Venus, Mercury (when well-placed)
- **Malefic Transits**: Saturn, Mars, Rahu, Ketu
- **Neutral**: Sun, Moon (depending on natal chart)

## Compatibility Analysis

### Guna Milan (Ashtakoota)
```
1. Varna: 1 point     5. Gana: 6 points
2. Vashya: 2 points   6. Rashi: 7 points
3. Tara: 3 points     7. Nadi: 8 points
4. Yoni: 4 points     8. Bhakoot: 7 points
Total: 36 points
```

### Scoring
- **Above 27**: Excellent compatibility
- **20-27**: Good compatibility
- **15-20**: Average compatibility
- **Below 15**: Poor compatibility

## Advanced Calculations

### Vimsottari Dasha Subdivisions
- **Antardasha**: Sub-periods within major periods
- **Pratyantardasha**: Sub-sub-periods
- **Calculation**: Proportional distribution based on planetary periods

### Divisional Charts (Vargas)
- **D1**: Rashi Chart (Main birth chart)
- **D2**: Hora Chart (Wealth)
- **D3**: Drekkana Chart (Siblings)
- **D9**: Navamsa Chart (Marriage, Dharma)
- **D10**: Dasamsa Chart (Career)
- **D12**: Dwadasamsa Chart (Parents)

## Implementation Notes

### Precision
- All calculations use double precision floating-point arithmetic
- Swiss Ephemeris provides accuracy to arc-seconds
- Ayanamsa calculations account for proper astronomical precession

### Error Handling
- Invalid dates are caught and handled gracefully
- Geographic coordinates are validated
- Timezone handling uses pytz for accuracy

### Performance
- Calculations are optimized for speed while maintaining accuracy
- Caching is used where appropriate for repeated calculations
- Memory usage is minimized through efficient data structures

## References

1. Swiss Ephemeris Documentation
2. Brihat Parashara Hora Shastra
3. Jaimini Sutras
4. Phaladeepika
5. Saravali
6. Modern Vedic Astrology texts

This documentation provides the theoretical foundation and practical implementation details for all astrological calculations in AstralMath.
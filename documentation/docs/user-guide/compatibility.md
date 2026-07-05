# Compatibility Analysis

Guna Milan is the traditional Vedic method for assessing relationship compatibility between two people based on their Moon nakshatras.

## Understanding Guna Milan

The system evaluates 8 aspects (Ashta Kuta) worth a total of 36 points:

| Kuta | Points | Significance |
|------|--------|--------------|
| Varna | 1 | Spiritual compatibility |
| Vashya | 2 | Mutual attraction |
| Tara | 3 | Destiny alignment |
| Yoni | 4 | Physical compatibility |
| Graha Maitri | 5 | Mental compatibility |
| Gana | 6 | Temperament match |
| Bhakoot | 7 | Love and affection |
| Nadi | 8 | Health and progeny |

**Total: 36 points**

## Calculating Compatibility

### Python

```python
from astralmath import VedicChart, calculate_compatibility
from datetime import datetime
import pytz

# Create charts for both people
tz = pytz.timezone('Asia/Kolkata')

person1_time = datetime(1990, 5, 15, 14, 30, tzinfo=tz)
chart1 = VedicChart(person1_time, 28.6139, 77.2090, 'Asia/Kolkata')

person2_time = datetime(1988, 8, 22, 9, 45, tzinfo=tz)
chart2 = VedicChart(person2_time, 19.0760, 72.8777, 'Asia/Kolkata')

# Calculate compatibility
result = calculate_compatibility(chart1, chart2)

print(f"Total Score: {result['total_score']}/36")
print(f"Compatibility: {result['percentage']:.1f}%")
```

### CLI

```bash
astralmath compatibility \
  --year1 1990 --month1 5 --day1 15 --hour1 14 --minute1 30 \
  --latitude1 28.6139 --longitude1 77.2090 --timezone1 Asia/Kolkata \
  --year2 1988 --month2 8 --day2 22 --hour2 9 --minute2 45 \
  --latitude2 19.0760 --longitude2 72.8777 --timezone2 Asia/Kolkata
```

### Web API

```bash
curl -X POST http://localhost:8000/compatibility \
  -H "Content-Type: application/json" \
  -d '{
    "person1": {
      "year": 1990, "month": 5, "day": 15,
      "hour": 14, "minute": 30,
      "latitude": 28.6139, "longitude": 77.2090,
      "timezone": "Asia/Kolkata"
    },
    "person2": {
      "year": 1988, "month": 8, "day": 22,
      "hour": 9, "minute": 45,
      "latitude": 19.0760, "longitude": 72.8777,
      "timezone": "Asia/Kolkata"
    }
  }'
```

## Score Interpretation

| Score Range | Compatibility |
|-------------|---------------|
| 0-18 | Not recommended |
| 18-24 | Average, challenges expected |
| 24-32 | Good compatibility |
| 32-36 | Excellent match |

## The Eight Kutas Explained

### 1. Varna (1 point)

Spiritual/ego compatibility based on caste of Moon signs:

| Varna | Signs |
|-------|-------|
| Brahmin | Cancer, Scorpio, Pisces |
| Kshatriya | Aries, Leo, Sagittarius |
| Vaishya | Taurus, Virgo, Capricorn |
| Shudra | Gemini, Libra, Aquarius |

**Scoring**: Boy's varna same or higher = 1 point

### 2. Vashya (2 points)

Mutual control and attraction:

| Category | Signs |
|----------|-------|
| Quadruped | Aries, Taurus, 2nd half Sagittarius, 1st half Capricorn |
| Human | Gemini, Virgo, Libra, 1st half Sagittarius, Aquarius |
| Water | Cancer, Pisces, 2nd half Capricorn |
| Wild | Leo |
| Insect | Scorpio |

### 3. Tara (3 points)

Nakshatra relationship based on counting from girl's to boy's nakshatra:

```python
# Count from girl's nakshatra to boy's
count = (boy_nakshatra - girl_nakshatra) % 27 + 1
tara = count % 9

# Favorable taras: 1, 2, 4, 6, 8, 9
# Unfavorable: 3, 5, 7
```

### 4. Yoni (4 points)

Physical/sexual compatibility based on nakshatra animals:

| Animal Pair | Points |
|-------------|--------|
| Same animal | 4 |
| Friendly animals | 3 |
| Neutral animals | 2 |
| Enemy animals | 1 |
| Sworn enemies | 0 |

### 5. Graha Maitri (5 points)

Mental compatibility based on Moon sign lords' relationship:

| Relationship | Points |
|--------------|--------|
| Both friends or same | 5 |
| One friend, one neutral | 4 |
| Both neutral | 3 |
| One friend, one enemy | 1 |
| One neutral, one enemy | 0.5 |
| Both enemies | 0 |

### 6. Gana (6 points)

Temperament compatibility:

| Gana Pair | Points |
|-----------|--------|
| Same gana | 6 |
| Deva-Manushya | 5 |
| Manushya-Rakshasa | 1 |
| Deva-Rakshasa | 0 |

### 7. Bhakoot (7 points)

Love and affection based on Moon sign positions:

**Inauspicious combinations (0 points)**:
- 2/12 (Dwirdwadash)
- 6/8 (Shadashtak)
- 5/9 (Navamansh) - sometimes considered

**All other combinations**: 7 points

### 8. Nadi (8 points)

Health and genetic compatibility:

| Nadi | Nakshatras |
|------|------------|
| Aadi (Vata) | Ashwini, Ardra, Punarvasu, Uttara Phalguni, Hasta, Jyeshtha, Mula, Shatabhisha, Purva Bhadrapada |
| Madhya (Pitta) | Bharani, Mrigashira, Pushya, Purva Phalguni, Chitra, Anuradha, Purva Ashadha, Dhanishta, Uttara Bhadrapada |
| Antya (Kapha) | Krittika, Rohini, Ashlesha, Magha, Swati, Vishakha, Uttara Ashadha, Shravana, Revati |

**Same nadi = 0 points** (Nadi Dosha - considered serious)

## Detailed Results

```python
result = calculate_compatibility(chart1, chart2)

# Access individual scores
print("Detailed Scores:")
for kuta, score in result['detailed_scores'].items():
    max_score = {'varna': 1, 'vashya': 2, 'tara': 3, 'yoni': 4,
                 'graha_maitri': 5, 'gana': 6, 'bhakoot': 7, 'nadi': 8}
    print(f"  {kuta}: {score}/{max_score.get(kuta, '?')}")
```

## Exceptions and Remedies

Certain combinations can neutralize doshas:

1. **Nadi Dosha exception**: If both have same nakshatra but different padas
2. **Bhakoot exception**: Strong Jupiter placement can reduce 6/8 dosha
3. **Rajju Dosha**: Additional check for some traditions

## Beyond Guna Milan

Comprehensive compatibility should also consider:

- **Mangal Dosha**: Mars placement in 1st, 4th, 7th, 8th, or 12th house
- **Chart comparison**: Overall planetary positions
- **Dasha timing**: Current and upcoming periods for both

## Related Topics

- [Birth Charts](birth-charts.md)
- [Nakshatras](nakshatras.md)
- [Planetary Positions](planets.md)

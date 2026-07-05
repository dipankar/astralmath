# Compatibility Analysis Tutorial

Learn how to analyze relationship compatibility using AstralMath's Guna Milan system.

## What You'll Learn

- How to calculate compatibility scores
- Understanding the 8 Kutas
- Interpreting results
- Beyond basic compatibility

## Prerequisites

- AstralMath installed
- Birth details for two people

## Step 1: Gather Birth Information

You need details for both individuals:

**Person 1:**
- Date: May 15, 1990
- Time: 2:30 PM
- Place: New Delhi (28.6139, 77.2090)

**Person 2:**
- Date: August 22, 1988
- Time: 9:45 AM
- Place: Mumbai (19.0760, 72.8777)

## Step 2: Create Both Charts

```python
from astralmath import VedicChart, calculate_compatibility
from datetime import datetime
import pytz

# Person 1
tz1 = pytz.timezone('Asia/Kolkata')
birth1 = tz1.localize(datetime(1990, 5, 15, 14, 30))
chart1 = VedicChart(birth1, 28.6139, 77.2090, 'Asia/Kolkata')

# Person 2
tz2 = pytz.timezone('Asia/Kolkata')
birth2 = tz2.localize(datetime(1988, 8, 22, 9, 45))
chart2 = VedicChart(birth2, 19.0760, 72.8777, 'Asia/Kolkata')

print("Charts created successfully!")
```

## Step 3: Calculate Compatibility

```python
# Calculate Guna Milan
result = calculate_compatibility(chart1, chart2)

print(f"\nCompatibility Score: {result['total_score']}/36")
print(f"Percentage: {result['total_score'] / 36 * 100:.1f}%")
```

## Step 4: View Detailed Scores

```python
print("\n=== DETAILED KUTA SCORES ===\n")

kutas = {
    'varna': ('Varna', 1, 'Spiritual compatibility'),
    'vashya': ('Vashya', 2, 'Mutual attraction'),
    'tara': ('Tara', 3, 'Destiny alignment'),
    'yoni': ('Yoni', 4, 'Physical compatibility'),
    'graha_maitri': ('Graha Maitri', 5, 'Mental compatibility'),
    'gana': ('Gana', 6, 'Temperament match'),
    'bhakoot': ('Bhakoot', 7, 'Love and affection'),
    'nadi': ('Nadi', 8, 'Health and progeny')
}

for key, (name, max_points, description) in kutas.items():
    score = result['detailed_scores'].get(key, 0)
    bar = '█' * score + '░' * (max_points - score)
    print(f"{name:15s} [{bar}] {score}/{max_points}")
    print(f"                {description}")
    print()
```

## Understanding Each Kuta

### 1. Varna (1 point) - Spiritual Ego

Compares spiritual development levels:

```python
moon1 = chart1.planets['MO']
moon2 = chart2.planets['MO']

VARNA = {
    4: 'Brahmin', 8: 'Brahmin', 12: 'Brahmin',   # Water signs
    1: 'Kshatriya', 5: 'Kshatriya', 9: 'Kshatriya',  # Fire signs
    2: 'Vaishya', 6: 'Vaishya', 10: 'Vaishya',   # Earth signs
    3: 'Shudra', 7: 'Shudra', 11: 'Shudra'      # Air signs
}

print(f"Person 1 Varna: {VARNA.get(moon1.sign, 'Unknown')}")
print(f"Person 2 Varna: {VARNA.get(moon2.sign, 'Unknown')}")
```

**Scoring:**
- Boy's varna equal or higher than girl's = 1 point
- Otherwise = 0 points

### 2. Vashya (2 points) - Dominance

Determines who influences whom:

```python
# Categories based on Moon sign
VASHYA_CATEGORY = {
    1: 'Quadruped', 2: 'Quadruped',  # Aries, Taurus
    3: 'Human', 4: 'Water',          # Gemini, Cancer
    5: 'Wild', 6: 'Human',           # Leo, Virgo
    7: 'Human', 8: 'Insect',         # Libra, Scorpio
    9: 'Quadruped/Human', 10: 'Quadruped/Water',  # Sag, Cap
    11: 'Human', 12: 'Water'         # Aquarius, Pisces
}
```

**Scoring:**
- Both same category = 2 points
- One is food for other = 1 point
- Enemies = 0 points

### 3. Tara (3 points) - Birth Star

Based on counting from bride's nakshatra to groom's:

```python
nak1 = chart1.planets['MO'].nakshatra.index
nak2 = chart2.planets['MO'].nakshatra.index

count = (nak2 - nak1) % 27 + 1
tara = count % 9

TARA_NAMES = {
    1: 'Janma', 2: 'Sampat', 3: 'Vipat',
    4: 'Kshema', 5: 'Pratyak', 6: 'Sadhana',
    7: 'Vadha', 8: 'Mitra', 0: 'Atimitra'
}

print(f"Tara: {TARA_NAMES.get(tara, 'Unknown')}")
```

**Scoring:**
- Favorable taras (2, 4, 6, 8, 9) = 3 points
- Neutral = 1.5 points
- Unfavorable (3, 5, 7) = 0 points

### 4. Yoni (4 points) - Sexual Compatibility

Based on nakshatra animal symbols:

```python
# Nakshatra animals
NAKSHATRA_YONI = {
    0: 'Horse', 1: 'Elephant', 2: 'Goat',
    3: 'Snake', 4: 'Snake', 5: 'Dog',
    6: 'Cat', 7: 'Goat', 8: 'Cat',
    9: 'Rat', 10: 'Rat', 11: 'Cow',
    12: 'Buffalo', 13: 'Tiger', 14: 'Buffalo',
    15: 'Tiger', 16: 'Hare', 17: 'Hare',
    18: 'Dog', 19: 'Monkey', 20: 'Mongoose',
    21: 'Monkey', 22: 'Lion', 23: 'Horse',
    24: 'Lion', 25: 'Cow', 26: 'Elephant'
}

yoni1 = NAKSHATRA_YONI[chart1.planets['MO'].nakshatra.index]
yoni2 = NAKSHATRA_YONI[chart2.planets['MO'].nakshatra.index]

print(f"Person 1 Yoni: {yoni1}")
print(f"Person 2 Yoni: {yoni2}")
```

**Scoring:**
- Same yoni = 4 points
- Friendly = 3 points
- Neutral = 2 points
- Enemy = 1 point
- Sworn enemies = 0 points

### 5. Graha Maitri (5 points) - Mental Harmony

Based on Moon sign lords' relationship:

```python
SIGN_LORD = {
    1: 'MA', 2: 'VE', 3: 'ME', 4: 'MO',
    5: 'SU', 6: 'ME', 7: 'VE', 8: 'MA',
    9: 'JU', 10: 'SA', 11: 'SA', 12: 'JU'
}

lord1 = SIGN_LORD[chart1.planets['MO'].sign]
lord2 = SIGN_LORD[chart2.planets['MO'].sign]

print(f"Moon Sign Lord 1: {lord1}")
print(f"Moon Sign Lord 2: {lord2}")
```

### 6. Gana (6 points) - Temperament

Three temperament types:

```python
NAKSHATRA_GANA = {
    'Deva': [0, 4, 6, 7, 12, 14, 16, 21, 26],      # Divine
    'Manushya': [1, 3, 5, 10, 11, 19, 20, 24, 25], # Human
    'Rakshasa': [2, 8, 9, 13, 15, 17, 18, 22, 23]  # Demonic
}

def get_gana(nakshatra_index):
    for gana, naks in NAKSHATRA_GANA.items():
        if nakshatra_index in naks:
            return gana
    return 'Unknown'

gana1 = get_gana(chart1.planets['MO'].nakshatra.index)
gana2 = get_gana(chart2.planets['MO'].nakshatra.index)

print(f"Person 1 Gana: {gana1}")
print(f"Person 2 Gana: {gana2}")
```

**Scoring:**
- Same gana = 6 points
- Deva-Manushya = 5 points
- Manushya-Rakshasa = 1 point
- Deva-Rakshasa = 0 points

### 7. Bhakoot (7 points) - Love

Based on Moon sign positions relative to each other:

```python
sign1 = chart1.planets['MO'].sign
sign2 = chart2.planets['MO'].sign

diff = abs(sign1 - sign2)
if diff > 6:
    diff = 12 - diff

print(f"Sign difference: {diff}")

# Inauspicious: 2/12, 6/8, (5/9 sometimes)
if diff in [2, 6]:
    print("Bhakoot Dosha present")
else:
    print("Bhakoot favorable")
```

### 8. Nadi (8 points) - Health/Genetics

Most important kuta - same nadi is considered serious:

```python
NAKSHATRA_NADI = {
    'Aadi': [0, 5, 6, 11, 12, 17, 18, 23, 24],
    'Madhya': [1, 4, 7, 10, 13, 16, 19, 22, 25],
    'Antya': [2, 3, 8, 9, 14, 15, 20, 21, 26]
}

def get_nadi(nakshatra_index):
    for nadi, naks in NAKSHATRA_NADI.items():
        if nakshatra_index in naks:
            return nadi
    return 'Unknown'

nadi1 = get_nadi(chart1.planets['MO'].nakshatra.index)
nadi2 = get_nadi(chart2.planets['MO'].nakshatra.index)

print(f"Person 1 Nadi: {nadi1}")
print(f"Person 2 Nadi: {nadi2}")

if nadi1 == nadi2:
    print("WARNING: Nadi Dosha - Same nadi (0 points)")
else:
    print("Nadi compatible (8 points)")
```

## Interpreting Results

```python
def interpret_compatibility(result):
    """Provide interpretation of compatibility score."""

    score = result['total_score']

    print("\n" + "=" * 50)
    print("         COMPATIBILITY INTERPRETATION")
    print("=" * 50)

    print(f"\nTotal Score: {score}/36 ({score/36*100:.1f}%)")

    if score >= 32:
        verdict = "Excellent Match"
        desc = "Highly compatible. The relationship has strong foundations."
    elif score >= 24:
        verdict = "Good Match"
        desc = "Good compatibility. Minor adjustments may be needed."
    elif score >= 18:
        verdict = "Average Match"
        desc = "Moderate compatibility. Requires effort from both sides."
    else:
        verdict = "Challenging Match"
        desc = "Lower compatibility. Significant challenges expected."

    print(f"\nVerdict: {verdict}")
    print(f"\n{desc}")

    # Check for major doshas
    print("\n--- Important Notes ---")

    if result['detailed_scores'].get('nadi', 0) == 0:
        print("⚠ Nadi Dosha present - consult for remedies")

    if result['detailed_scores'].get('bhakoot', 0) == 0:
        print("⚠ Bhakoot Dosha present - may affect harmony")

    return verdict

interpret_compatibility(result)
```

## Complete Compatibility Report

```python
def full_compatibility_report(chart1, chart2):
    """Generate comprehensive compatibility report."""

    result = calculate_compatibility(chart1, chart2)

    print("\n" + "=" * 60)
    print("           VEDIC COMPATIBILITY REPORT")
    print("=" * 60)

    # Moon information
    moon1 = chart1.planets['MO']
    moon2 = chart2.planets['MO']

    print("\n--- Person 1 ---")
    print(f"Moon Sign: {moon1.sign}")
    print(f"Moon Nakshatra: {moon1.nakshatra.name}")

    print("\n--- Person 2 ---")
    print(f"Moon Sign: {moon2.sign}")
    print(f"Moon Nakshatra: {moon2.nakshatra.name}")

    # Score breakdown
    print("\n--- Kuta Scores ---")
    print("-" * 40)

    total = 0
    for kuta, (name, max_p, desc) in kutas.items():
        score = result['detailed_scores'].get(kuta, 0)
        total += score
        status = '✓' if score == max_p else '○' if score > 0 else '✗'
        print(f"{status} {name:15s}: {score}/{max_p}")

    print("-" * 40)
    print(f"  {'TOTAL':15s}: {total}/36")

    # Final verdict
    interpret_compatibility(result)

    return result

# Run full report
result = full_compatibility_report(chart1, chart2)
```

## CLI Method

```bash
astralmath compatibility \
  --year1 1990 --month1 5 --day1 15 \
  --hour1 14 --minute1 30 \
  --latitude1 28.6139 --longitude1 77.2090 \
  --timezone1 Asia/Kolkata \
  --year2 1988 --month2 8 --day2 22 \
  --hour2 9 --minute2 45 \
  --latitude2 19.0760 --longitude2 72.8777 \
  --timezone2 Asia/Kolkata
```

## Beyond Guna Milan

Traditional compatibility also considers:

1. **Mangal Dosha** - Mars in 1, 4, 7, 8, or 12
2. **Chart Comparison** - Full planetary analysis
3. **Dasha Compatibility** - Timing of both charts
4. **House Lord Exchange** - Deeper connections

## Next Steps

- [Birth Charts](../user-guide/birth-charts.md) - Understanding charts
- [Dashas](understanding-dashas.md) - Timing predictions
- [Compatibility Guide](../user-guide/compatibility.md) - Complete reference

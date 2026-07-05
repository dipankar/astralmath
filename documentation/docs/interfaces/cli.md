# CLI Commands

AstralMath provides a command-line interface for quick astrological calculations without writing code.

## Installation

The CLI is automatically available after installing AstralMath:

```bash
# Verify installation
astralmath --version
```

## Global Options

| Option | Description |
|--------|-------------|
| `--version` | Show version and exit |
| `--help` | Show help message |

## Commands

### chart

Generate a birth chart visualization:

```bash
astralmath chart \
  --year 1990 --month 5 --day 15 \
  --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 \
  --timezone Asia/Kolkata \
  --output my_chart.png
```

#### Options

| Option | Required | Description |
|--------|----------|-------------|
| `--year` | Yes | Birth year |
| `--month` | Yes | Birth month (1-12) |
| `--day` | Yes | Birth day (1-31) |
| `--hour` | Yes | Birth hour (0-23) |
| `--minute` | Yes | Birth minute (0-59) |
| `--latitude` | Yes | Birth latitude |
| `--longitude` | Yes | Birth longitude |
| `--timezone` | Yes | Timezone (e.g., Asia/Kolkata) |
| `--output` | No | Output filename (default: chart.png) |

### planets

Display planetary positions:

```bash
astralmath planets \
  --year 1990 --month 5 --day 15 \
  --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 \
  --timezone Asia/Kolkata
```

#### Output

```
Planet Positions
================
SU: 54.25° in Taurus (Sign 2), House 9, Rohini Nakshatra
MO: 123.45° in Leo (Sign 5), House 12, Magha Nakshatra
MA: 89.32° in Gemini (Sign 3), House 10, Mrigashira Nakshatra
...
```

### dashas

Display Vimshottari dasha periods:

```bash
astralmath dashas \
  --year 1990 --month 5 --day 15 \
  --hour 14 --minute 30 \
  --latitude 28.6139 --longitude 77.2090 \
  --timezone Asia/Kolkata
```

#### Options

| Option | Required | Description |
|--------|----------|-------------|
| `--count` | No | Number of periods to show (default: 10) |

#### Output

```
Vimshottari Dasha Periods
=========================
Current: Venus Mahadasha, Saturn Antardasha

Upcoming Periods:
1. Venus: 1990-05-15 to 2010-05-15
2. Sun: 2010-05-15 to 2016-05-15
3. Moon: 2016-05-15 to 2026-05-15
...
```

### compatibility

Calculate compatibility between two charts:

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

#### Output

```
Compatibility Analysis
======================
Total Score: 28/36 (77.8%)

Detailed Scores:
  Varna:       1/1
  Vashya:      2/2
  Tara:        3/3
  Yoni:        3/4
  Graha Maitri: 4/5
  Gana:        6/6
  Bhakoot:     7/7
  Nadi:        2/8

Recommendation: Good compatibility
```

## Common Parameters

### Location Finding

Find coordinates for your city:

| City | Latitude | Longitude | Timezone |
|------|----------|-----------|----------|
| New Delhi | 28.6139 | 77.2090 | Asia/Kolkata |
| Mumbai | 19.0760 | 72.8777 | Asia/Kolkata |
| Chennai | 13.0827 | 80.2707 | Asia/Kolkata |
| Kolkata | 22.5726 | 88.3639 | Asia/Kolkata |
| London | 51.5074 | -0.1278 | Europe/London |
| New York | 40.7128 | -74.0060 | America/New_York |
| Los Angeles | 34.0522 | -118.2437 | America/Los_Angeles |
| Sydney | -33.8688 | 151.2093 | Australia/Sydney |

### Timezone Format

Use IANA timezone names:

```bash
# Correct
--timezone Asia/Kolkata
--timezone America/New_York
--timezone Europe/London

# Incorrect
--timezone IST
--timezone EST
--timezone GMT+5:30
```

## Examples

### Generate Chart for Delhi Birth

```bash
astralmath chart \
  --year 1985 --month 3 --day 21 \
  --hour 6 --minute 15 \
  --latitude 28.6139 --longitude 77.2090 \
  --timezone Asia/Kolkata \
  --output delhi_chart.png
```

### Quick Planet Check

```bash
astralmath planets \
  --year 2000 --month 1 --day 1 \
  --hour 0 --minute 0 \
  --latitude 0 --longitude 0 \
  --timezone UTC
```

### Compatibility for Mumbai Couple

```bash
astralmath compatibility \
  --year1 1992 --month1 7 --day1 10 \
  --hour1 11 --minute1 30 \
  --latitude1 19.0760 --longitude1 72.8777 \
  --timezone1 Asia/Kolkata \
  --year2 1990 --month2 12 --day2 5 \
  --hour2 14 --minute2 0 \
  --latitude2 19.0760 --longitude2 72.8777 \
  --timezone2 Asia/Kolkata
```

## Output Formats

### Chart Images

Charts are saved as PNG images with:
- North Indian style layout
- Planet placements in houses
- Sign indicators

### Text Output

Text output uses formatted tables and can be redirected:

```bash
# Save to file
astralmath planets ... > planets.txt

# Pipe to other tools
astralmath planets ... | grep "Moon"
```

## Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| "Invalid date" | Date doesn't exist | Check day/month values |
| "Invalid timezone" | Unknown timezone | Use IANA format |
| "Ephemeris error" | Calculation issue | Check date range |

## Tips

1. **Quote timezone**: Some shells need quotes: `--timezone "Asia/Kolkata"`
2. **Decimal coordinates**: Use decimal degrees, not DMS
3. **24-hour time**: Always use 24-hour format for hour
4. **Negative longitude**: Western hemisphere uses negative values

## Next Steps

- [Python Library](python-library.md) - Programmatic access
- [Web API](web-api.md) - REST endpoints
- [Web UI](web-ui.md) - Browser interface

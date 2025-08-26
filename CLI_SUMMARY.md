# AstroGuide CLI - Development Summary

## Overview

We've successfully developed a comprehensive command-line interface for AstroGuide using Python's built-in `argparse` module. The CLI provides access to all core astrological calculations and visualizations through simple command-line commands.

## Implemented Commands

1. **chart** - Generate a Vedic birth chart visualization
   - Creates a North Indian style chart as a PNG image
   - Accepts birth date, time, location, and timezone
   - Customizable output filename

2. **planets** - Display planetary positions
   - Shows detailed planetary positions including sign, house, and nakshatra
   - Accepts birth date, time, location, and timezone

3. **dashas** - Display Vimshottari dasha periods
   - Shows current and future dasha periods
   - Displays 10 periods by default

4. **compatibility** - Calculate compatibility between two charts
   - Computes a compatibility score between two individuals
   - Provides a detailed description of the compatibility

5. **--version** - Display the version of AstroGuide

## Usage Examples

### Generate a Birth Chart
```bash
astroguide chart --year 1990 --month 5 --day 15 --hour 14 --minute 30 --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata --output my_chart.png
```

### Show Planetary Positions
```bash
astroguide planets --year 1990 --month 5 --day 15 --hour 14 --minute 30 --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata
```

### Show Dasha Periods
```bash
astroguide dashas --year 1990 --month 5 --day 15 --hour 14 --minute 30 --latitude 28.6139 --longitude 77.2090 --timezone Asia/Kolkata
```

### Calculate Compatibility
```bash
astroguide compatibility --year1 1990 --month1 5 --day1 15 --hour1 14 --minute1 30 --latitude1 28.6139 --longitude1 77.2090 --timezone1 Asia/Kolkata --year2 1992 --month2 8 --day2 20 --hour2 10 --minute2 0 --latitude2 28.6139 --longitude2 77.2090 --timezone2 Asia/Kolkata
```

### Show Version
```bash
astroguide --version
```

## Design Decisions

1. **Framework Choice**: We chose `argparse` over `typer` due to compatibility issues with the current version of Typer and Click. `argparse` is part of the Python standard library and provides reliable functionality.

2. **Error Handling**: All commands include comprehensive error handling to provide clear feedback to users when issues occur.

3. **Timezone Support**: All commands support timezone specification for accurate calculations.

4. **Extensibility**: The CLI is structured to easily add new commands and features as the AstroGuide library expands.

## Future Enhancements

1. Add more astrological calculations (transits, ashtakavarga, etc.)
2. Add support for different chart styles (South Indian, etc.)
3. Add export options for chart data (JSON, CSV)
4. Add configuration file support for default values
5. Add interactive mode for guided chart creation

## Testing

All CLI commands have been tested with sample data and are working correctly. The CLI integrates seamlessly with the core AstroGuide library.
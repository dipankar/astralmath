from datetime import datetime
import pytz
from astroguide import VedicChart

# Create a sample chart
date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.UTC)
lat, lon = 28.6139, 77.2090  # New Delhi
chart = VedicChart(date, lat, lon, 'Asia/Kolkata')

print("Chart generated successfully!")
print(f"Ascendant: {chart.ascendant}")
print("Planets:")
for planet in chart.planets.values():
    print(f"  {planet.name}: Sign {planet.sign}, House {planet.house}")
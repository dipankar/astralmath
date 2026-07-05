"""
ChartBuilder - Builder pattern for creating VedicChart objects.

Allows flexible, selective calculation of chart components
instead of forcing all calculations at once.
"""

from datetime import datetime
from .chart import VedicChart
from .planets import Planet
from .houses import House
from .nakshatras import Nakshatra
from .aspects import calculate_aspects
from .yoga import check_advanced_yogas, find_yogas
from .utils import calculate_ayanamsa
from .calculations import (
    calculate_vimshottari_dasha,
    calculate_transits,
    calculate_ashtakavarga,
    calculate_sarvatobhadra_chakra,
    calculate_shadbala
)
from .jaimini import JaiminiChart
import swisseph as swe


class ChartBuilder:
    """
    Builder for creating VedicChart objects with selective calculations.

    Usage:
        chart = (ChartBuilder(date, lat, lon, timezone)
                .with_planets()
                .with_houses()
                .with_aspects()
                .with_yogas()
                .build())

    Or for a full chart:
        chart = ChartBuilder.build_full(date, lat, lon, timezone)
    """

    def __init__(self, date, lat, lon, timezone):
        """
        Initialize builder with birth data.

        Args:
            date: Birth datetime object
            lat: Latitude (float)
            lon: Longitude (float)
            timezone: Timezone string (e.g., 'Asia/Kolkata')
        """
        self.date = date
        self.lat = lat
        self.lon = lon
        self.timezone = timezone

        # Initialize empty chart data
        self._ayanamsa = None
        self._planets = None
        self._houses = None
        self._ascendant = None
        self._aspects = None
        self._yogas = None
        self._shadbala = None
        self._advanced_yogas = None
        self._vimshottari_dasha = None
        self._ashtakavarga = None
        self._sarvatobhadra_chakra = None
        self._jaimini_chart = None

    def with_ayanamsa(self):
        """Calculate ayanamsa."""
        self._ayanamsa = calculate_ayanamsa(self.date)
        return self

    def with_planets(self):
        """Calculate planetary positions."""
        if self._ayanamsa is None:
            self.with_ayanamsa()

        self._planets = {}
        jd = swe.julday(self.date.year, self.date.month, self.date.day,
                       self.date.hour + self.date.minute/60.0)

        planet_mappings = {
            'SU': swe.SUN, 'MO': swe.MOON, 'MA': swe.MARS,
            'ME': swe.MERCURY, 'JU': swe.JUPITER, 'VE': swe.VENUS,
            'SA': swe.SATURN, 'RA': swe.MEAN_NODE, 'KE': swe.MEAN_NODE
        }

        for planet, swe_planet in planet_mappings.items():
            if planet == 'KE':
                rahu_long = swe.calc_ut(jd, swe.MEAN_NODE)[0][0]
                longitude = (rahu_long + 180) % 360
            else:
                longitude = swe.calc_ut(jd, swe_planet)[0][0]

            longitude = (longitude - self._ayanamsa + 360) % 360
            self._planets[planet] = Planet(planet, longitude)

        return self

    def with_houses(self):
        """Calculate house cusps."""
        if self._ayanamsa is None:
            self.with_ayanamsa()

        self._houses = {}
        jd = swe.julday(self.date.year, self.date.month, self.date.day,
                       self.date.hour + self.date.minute/60.0)

        hsys = b'P'  # Placidus house system
        houses_long = swe.houses(jd, self.lat, self.lon, hsys)[0]

        for i in range(12):
            longitude = (houses_long[i] - self._ayanamsa + 360) % 360
            self._houses[i+1] = House(i+1, longitude)

        return self

    def with_ascendant(self):
        """Calculate ascendant."""
        if self._houses is None:
            self.with_houses()

        self._ascendant = self._houses[1].longitude
        return self

    def with_planets_in_houses(self):
        """Assign planets to houses."""
        if self._planets is None:
            self.with_planets()
        if self._houses is None:
            self.with_houses()

        for planet in self._planets.values():
            for house_num, house in self._houses.items():
                next_house_num = 1 if house_num == 12 else house_num + 1
                next_house = self._houses[next_house_num]
                if house.contains(planet.longitude, next_house.longitude):
                    house.add_planet(planet)
                    break

        return self

    def with_aspects(self):
        """Calculate planetary aspects."""
        if self._planets is None:
            self.with_planets()

        self._aspects = calculate_aspects(self._planets)
        return self

    def with_yogas(self):
        """Detect yogas - requires full chart context."""
        # Need to build partial chart for yoga detection
        partial_chart = self._build_partial_chart()
        self._yogas = find_yogas(partial_chart)
        return self

    def with_strength(self):
        """Calculate shadbala (planetary strength)."""
        partial_chart = self._build_partial_chart()
        self._shadbala = calculate_shadbala(partial_chart)
        return self

    def with_advanced_yogas(self):
        """Detect advanced yogas."""
        partial_chart = self._build_partial_chart()
        self._advanced_yogas = check_advanced_yogas(partial_chart)
        return self

    def with_vimshottari_dasha(self):
        """Calculate vimshottari dasha periods."""
        if self._planets is None:
            self.with_planets()

        self._vimshottari_dasha = calculate_vimshottari_dasha(
            self._planets['MO'].longitude,
            self.date
        )
        return self

    def with_ashtakavarga(self):
        """Calculate ashtakavarga."""
        partial_chart = self._build_partial_chart()
        self._ashtakavarga = calculate_ashtakavarga(partial_chart)
        return self

    def with_sarvatobhadra_chakra(self):
        """Calculate sarvatobhadra chakra."""
        partial_chart = self._build_partial_chart()
        self._sarvatobhadra_chakra = calculate_sarvatobhadra_chakra(partial_chart)
        return self

    def with_jaimini(self):
        """Calculate Jaimini chart."""
        partial_chart = self._build_partial_chart()
        self._jaimini_chart = JaiminiChart(partial_chart)
        return self

    def build(self):
        """
        Build and return the VedicChart object.

        Returns:
            VedicChart: Fully constructed chart with selected calculations
        """
        # Create chart object
        chart = VedicChart.__new__(VedicChart)

        # Set basic attributes
        chart.date = self.date
        chart.lat = self.lat
        chart.lon = self.lon
        chart.timezone = self.timezone
        chart.ayanamsa = self._ayanamsa or calculate_ayanamsa(self.date)
        chart.planets = self._planets or {}
        chart.houses = self._houses or {}
        chart.ascendant = self._ascendant or 0.0
        chart.aspects = self._aspects or []
        chart.yogas = self._yogas or []
        chart.shadbala = self._shadbala or {}
        chart.advanced_yogas = self._advanced_yogas or []
        chart.vimshottari_dasha = self._vimshottari_dasha or []
        chart.ashtakavarga = self._ashtakavarga or {}
        chart.sarvatobhadra_chakra = self._sarvatobhadra_chakra or []
        chart.jaimini_chart = self._jaimini_chart

        return chart

    def _build_partial_chart(self):
        """Build a partial chart for calculations that need chart context."""
        # Ensure minimum required data
        if self._planets is None:
            self.with_planets()
        if self._houses is None:
            self.with_houses()
        if self._ascendant is None:
            self.with_ascendant()

        # Ensure planets are assigned to houses
        self.with_planets_in_houses()

        return self.build()

    @staticmethod
    def build_full(date, lat, lon, timezone):
        """
        Build a complete chart with all calculations (backward compatibility).

        Args:
            date: Birth datetime object
            lat: Latitude (float)
            lon: Longitude (float)
            timezone: Timezone string

        Returns:
            VedicChart: Complete chart with all calculations
        """
        return (ChartBuilder(date, lat, lon, timezone)
                .with_ayanamsa()
                .with_planets()
                .with_houses()
                .with_ascendant()
                .with_planets_in_houses()
                .with_aspects()
                .with_yogas()
                .with_strength()
                .with_advanced_yogas()
                .with_vimshottari_dasha()
                .with_ashtakavarga()
                .with_sarvatobhadra_chakra()
                .with_jaimini()
                .build())

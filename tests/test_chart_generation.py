"""
Test suite for birth chart generation functionality.
"""
import pytest
from datetime import datetime
import pytz
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from astralmath import VedicChart


class TestChartGeneration:
    """Test cases for Vedic chart generation."""

    def test_basic_chart_creation(self):
        """Test basic chart creation with valid parameters."""
        date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
        lat, lon = 28.6139, 77.2090  # New Delhi

        chart = VedicChart(date, lat, lon, 'Asia/Kolkata')

        assert chart is not None
        assert chart.ascendant is not None
        assert len(chart.planets) == 9  # 9 planets in Vedic astrology
        assert len(chart.houses) == 12  # 12 houses

    def test_planet_positions(self):
        """Test that all planets have valid positions."""
        date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
        lat, lon = 28.6139, 77.2090

        chart = VedicChart(date, lat, lon, 'Asia/Kolkata')

        expected_planets = ['SU', 'MO', 'MA', 'ME', 'JU', 'VE', 'SA', 'RA', 'KE']

        for planet_code in expected_planets:
            assert planet_code in chart.planets
            planet = chart.planets[planet_code]
            assert 0 <= planet.longitude < 360
            assert 1 <= planet.sign <= 12
            assert 1 <= planet.house <= 12

    def test_houses_calculation(self):
        """Test house calculations."""
        date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
        lat, lon = 28.6139, 77.2090

        chart = VedicChart(date, lat, lon, 'Asia/Kolkata')

        assert len(chart.houses) == 12
        for i in range(1, 13):
            house = chart.houses[i]
            assert house.number == i
            assert 0 <= house.longitude < 360
            assert 1 <= house.sign <= 12

    def test_dasha_calculation(self):
        """Test dasha period calculations."""
        date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
        lat, lon = 28.6139, 77.2090

        chart = VedicChart(date, lat, lon, 'Asia/Kolkata')

        assert chart.vimshottari_dasha is not None
        assert len(chart.vimshottari_dasha) > 0

    def test_yoga_detection(self):
        """Test yoga detection."""
        date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
        lat, lon = 28.6139, 77.2090

        chart = VedicChart(date, lat, lon, 'Asia/Kolkata')

        assert chart.yogas is not None
        # Yogas list can be empty, so just check it's a list
        assert isinstance(chart.yogas, list)

    def test_aspects_calculation(self):
        """Test aspect calculations."""
        date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
        lat, lon = 28.6139, 77.2090

        chart = VedicChart(date, lat, lon, 'Asia/Kolkata')

        assert chart.aspects is not None
        assert isinstance(chart.aspects, list)


if __name__ == "__main__":
    # Run a simple test for manual verification
    print("Running basic chart generation test...")

    date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
    lat, lon = 28.6139, 77.2090  # New Delhi
    chart = VedicChart(date, lat, lon, 'Asia/Kolkata')

    print("Chart generated successfully!")
    print(f"Ascendant: {chart.ascendant:.2f}°")
    print("Planets:")
    for planet in chart.planets.values():
        print(f"  {planet.name}: Sign {planet.sign}, House {planet.house}, Longitude {planet.longitude:.2f}°")

    print(f"\nNumber of detected yogas: {len(chart.yogas)}")
    print(f"Number of aspects: {len(chart.aspects)}")
    print(f"Number of dasha periods: {len(chart.vimshottari_dasha)}")
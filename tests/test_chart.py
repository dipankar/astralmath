import pytest
from datetime import datetime
import pytz
from astroguide.chart import VedicChart


def test_vedic_chart_creation():
    """Test that a VedicChart can be created with basic parameters."""
    # Arrange
    date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.UTC)
    lat, lon = 28.6139, 77.2090  # New Delhi
    
    # Act
    chart = VedicChart(date, lat, lon, 'Asia/Kolkata')
    
    # Assert
    assert chart is not None
    assert chart.date == date
    assert chart.lat == lat
    assert chart.lon == lon
    assert chart.timezone == 'Asia/Kolkata'
    assert hasattr(chart, 'planets')
    assert hasattr(chart, 'houses')
    assert hasattr(chart, 'ascendant')


def test_planets_in_chart():
    """Test that planets are correctly calculated in a chart."""
    # Arrange
    date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.UTC)
    lat, lon = 28.6139, 77.2090  # New Delhi
    
    # Act
    chart = VedicChart(date, lat, lon, 'Asia/Kolkata')
    
    # Assert
    assert 'SU' in chart.planets  # Sun
    assert 'MO' in chart.planets  # Moon
    assert 'MA' in chart.planets  # Mars
    assert 'ME' in chart.planets  # Mercury
    assert 'JU' in chart.planets  # Jupiter
    assert 'VE' in chart.planets  # Venus
    assert 'SA' in chart.planets  # Saturn
    assert 'RA' in chart.planets  # Rahu
    assert 'KE' in chart.planets  # Ketu


def test_houses_in_chart():
    """Test that houses are correctly calculated in a chart."""
    # Arrange
    date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.UTC)
    lat, lon = 28.6139, 77.2090  # New Delhi
    
    # Act
    chart = VedicChart(date, lat, lon, 'Asia/Kolkata')
    
    # Assert
    for i in range(1, 13):
        assert i in chart.houses
        assert chart.houses[i].number == i


if __name__ == "__main__":
    pytest.main([__file__])
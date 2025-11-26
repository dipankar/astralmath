"""
ChartService - Business logic for chart operations.

Centralizes chart creation and validation logic.
"""

from datetime import datetime
import pytz
from ..chart import VedicChart
from ..compatibility import calculate_compatibility


class ChartService:
    """Service for chart-related business logic."""

    @staticmethod
    def create_chart(year, month, day, hour, minute, latitude, longitude, timezone_str):
        """
        Create a Vedic chart from birth data.

        Args:
            year: Birth year
            month: Birth month (1-12)
            day: Birth day
            hour: Birth hour (0-23)
            minute: Birth minute (0-59)
            latitude: Geographic latitude
            longitude: Geographic longitude
            timezone_str: Timezone string (e.g., 'Asia/Kolkata')

        Returns:
            VedicChart: Complete birth chart

        Raises:
            ValueError: If timezone is invalid
        """
        # Validate timezone
        try:
            tz = pytz.timezone(timezone_str)
        except pytz.exceptions.UnknownTimeZoneError as e:
            raise ValueError(f"Invalid timezone: {timezone_str}") from e

        # Create datetime
        birth_datetime = datetime(year, month, day, hour, minute, tzinfo=tz)

        # Create chart
        chart = VedicChart(birth_datetime, latitude, longitude, timezone_str)

        return chart

    @staticmethod
    def calculate_compatibility_for_charts(chart1_data, chart2_data):
        """
        Calculate compatibility between two birth charts.

        Args:
            chart1_data: Dictionary with birth data for person 1
            chart2_data: Dictionary with birth data for person 2

        Returns:
            dict: Compatibility analysis

        Raises:
            ValueError: If timezone is invalid
        """
        # Create both charts
        chart1 = ChartService.create_chart(**chart1_data)
        chart2 = ChartService.create_chart(**chart2_data)

        # Calculate compatibility
        compatibility = calculate_compatibility(chart1, chart2)

        return compatibility

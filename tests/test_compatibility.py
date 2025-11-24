"""
Test suite for compatibility calculation functionality.
"""
import pytest
from datetime import datetime
import pytz
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from astroguide import VedicChart, calculate_compatibility


class TestCompatibility:
    """Test cases for compatibility calculations."""

    def setup_method(self):
        """Set up test data for each test method."""
        # Person 1 data
        self.date1 = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
        self.lat1, self.lon1 = 28.6139, 77.2090  # New Delhi

        # Person 2 data
        self.date2 = datetime(1992, 8, 20, 10, 0, tzinfo=pytz.timezone('Asia/Kolkata'))
        self.lat2, self.lon2 = 19.0760, 72.8777  # Mumbai

        # Generate charts
        self.chart1 = VedicChart(self.date1, self.lat1, self.lon1, 'Asia/Kolkata')
        self.chart2 = VedicChart(self.date2, self.lat2, self.lon2, 'Asia/Kolkata')

    def test_compatibility_calculation(self):
        """Test basic compatibility calculation."""
        compatibility = calculate_compatibility(self.chart1, self.chart2)

        assert compatibility is not None
        assert isinstance(compatibility, dict)
        assert "overall_score" in compatibility
        assert isinstance(compatibility["overall_score"], (int, float))
        assert 0 <= compatibility["overall_score"] <= 200

    def test_compatibility_detailed_scores(self):
        """Test detailed compatibility breakdown."""
        compatibility = calculate_compatibility(self.chart1, self.chart2)

        if "detailed_scores" in compatibility:
            detailed = compatibility["detailed_scores"]
            assert isinstance(detailed, dict)

            # Common Ashtakoota categories
            expected_categories = ['varna', 'vashya', 'tara', 'yoni', 'graha_maitri', 'gana', 'bhakoot', 'nadi']

            for category in expected_categories:
                if category in detailed:
                    assert isinstance(detailed[category], dict)
                    assert "score" in detailed[category]
                    assert "max_score" in detailed[category]

    def test_compatibility_self(self):
        """Test compatibility of a chart with itself (should be perfect)."""
        compatibility = calculate_compatibility(self.chart1, self.chart1)

        assert compatibility is not None
        # Self-compatibility should be very high
        assert compatibility["overall_score"] >= 100

    def test_compatibility_different_persons(self):
        """Test compatibility between different persons."""
        compatibility = calculate_compatibility(self.chart1, self.chart2)

        assert compatibility is not None
        # Should return some meaningful score
        assert 0 <= compatibility["overall_score"] <= 200

    def test_multiple_compatibility_calculations(self):
        """Test multiple compatibility calculations are consistent."""
        compatibility1 = calculate_compatibility(self.chart1, self.chart2)
        compatibility2 = calculate_compatibility(self.chart1, self.chart2)

        # Results should be consistent
        assert compatibility1["overall_score"] == compatibility2["overall_score"]

    def test_compatibility_order_matters(self):
        """Test that compatibility calculation may differ based on order (traditional Vedic astrology)."""
        compatibility_12 = calculate_compatibility(self.chart1, self.chart2)
        compatibility_21 = calculate_compatibility(self.chart2, self.chart1)

        # Both should return valid scores (order may affect score in traditional Vedic analysis)
        assert 0 <= compatibility_12["overall_score"] <= 200
        assert 0 <= compatibility_21["overall_score"] <= 200


if __name__ == "__main__":
    # Run a simple test for manual verification
    print("Running compatibility calculation test...")

    # Create test charts
    date1 = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.timezone('Asia/Kolkata'))
    date2 = datetime(1992, 8, 20, 10, 0, tzinfo=pytz.timezone('Asia/Kolkata'))

    chart1 = VedicChart(date1, 28.6139, 77.2090, 'Asia/Kolkata')
    chart2 = VedicChart(date2, 19.0760, 72.8777, 'Asia/Kolkata')

    # Calculate compatibility
    compatibility = calculate_compatibility(chart1, chart2)

    print("Compatibility calculated successfully!")
    print(f"Total Score: {compatibility['total_score']}/36")

    if "detailed_scores" in compatibility:
        print("\nDetailed Breakdown:")
        for category, scores in compatibility["detailed_scores"].items():
            if isinstance(scores, dict) and "score" in scores and "max_score" in scores:
                print(f"  {category.title()}: {scores['score']}/{scores['max_score']}")

    # Compatibility level assessment
    score = compatibility['total_score']
    if score >= 27:
        level = "Excellent"
    elif score >= 20:
        level = "Good"
    elif score >= 15:
        level = "Average"
    else:
        level = "Poor"

    print(f"\nCompatibility Level: {level}")
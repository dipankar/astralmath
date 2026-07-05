#!/usr/bin/env python3
"""
Test suite for the AstralMath web service API endpoints.
"""

import pytest
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from astralmath.web import app


class TestAPIEndpoints:
    """Test cases for web service API endpoints."""

    # Test data
    CHART_DATA = {
        "year": 1990,
        "month": 5,
        "day": 15,
        "hour": 14,
        "minute": 30,
        "latitude": 28.6139,
        "longitude": 77.2090,
        "timezone": "Asia/Kolkata"
    }

    COMPATIBILITY_DATA = {
        "person1": CHART_DATA,
        "person2": {
            "year": 1992,
            "month": 8,
            "day": 20,
            "hour": 10,
            "minute": 0,
            "latitude": 28.6139,
            "longitude": 77.2090,
            "timezone": "Asia/Kolkata"
        }
    }

    @pytest.fixture
    def client(self):
        return TestClient(app)

    def test_health_endpoint(self, client):
        """Test the health check endpoint."""
        resp = client.get("/health")
        assert resp.status_code == 200
        response = resp.json()
        assert "status" in response
        assert response["status"] == "healthy"

    def test_root_endpoint(self, client):
        """Test the root endpoint."""
        resp = client.get("/")
        assert resp.status_code == 200
        response = resp.json()
        assert "message" in response

    def test_chart_endpoint(self, client):
        """Test the chart generation endpoint."""
        resp = client.post("/chart", json=self.CHART_DATA)
        assert resp.status_code == 200
        response = resp.json()

        # Check required fields in response
        assert "ascendant" in response
        assert "planets" in response
        assert "houses" in response
        assert "dashas" in response

        # Validate data structure
        assert isinstance(response["ascendant"], (int, float))
        assert isinstance(response["planets"], dict)  # Now a dict for UI compatibility
        assert isinstance(response["houses"], list)
        assert isinstance(response["dashas"], list)
        assert isinstance(response["yogas"], list)

        # Check we have all 9 planets
        expected_planets = ['SU', 'MO', 'MA', 'ME', 'JU', 'VE', 'SA', 'RA', 'KE']
        for planet in expected_planets:
            assert planet in response["planets"]
            # Verify planet data structure
            planet_data = response["planets"][planet]
            assert "sign" in planet_data
            assert "house" in planet_data
            assert "nakshatra" in planet_data
            assert "longitude" in planet_data

        # Check we have 12 houses
        assert len(response["houses"]) == 12

        # Check dashas have correct field names
        if response["dashas"]:
            assert "planet" in response["dashas"][0]
            assert "start_date" in response["dashas"][0]
            assert "end_date" in response["dashas"][0]

    def test_compatibility_endpoint(self, client):
        """Test the compatibility calculation endpoint."""
        resp = client.post("/compatibility", json=self.COMPATIBILITY_DATA)
        assert resp.status_code == 200
        response = resp.json()

        # Check required fields in response (UI compatibility)
        assert "total_score" in response
        assert "score" in response  # Backward compatibility
        assert "details" in response
        assert "detailed_scores" in response

        # Validate compatibility score
        assert isinstance(response["total_score"], (int, float))
        assert isinstance(response["score"], (int, float))
        assert isinstance(response["detailed_scores"], dict)

    def test_chart_endpoint_invalid_data(self, client):
        """Test chart endpoint with invalid data."""
        invalid_data = {
            "year": "invalid",
            "month": 13,  # Invalid month
            "day": 32,    # Invalid day
        }

        resp = client.post("/chart", json=invalid_data)
        assert resp.status_code == 422  # Unprocessable Entity

    def test_planets_detail_endpoint(self, client):
        """Test planets detail endpoint."""
        resp = client.post("/planets/detail", json=self.CHART_DATA)
        assert resp.status_code == 200
        response = resp.json()
        assert isinstance(response, list)
        assert len(response) == 9  # 9 planets

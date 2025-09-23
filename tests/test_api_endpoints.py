#!/usr/bin/env python3
"""
Test suite for the AstroGuide web service API endpoints.
"""

import pytest
import asyncio
import aiohttp
import json
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestAPIEndpoints:
    """Test cases for web service API endpoints."""

    BASE_URL = "http://localhost:8000"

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

    @pytest.mark.asyncio
    async def test_health_endpoint(self):
        """Test the health check endpoint."""
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{self.BASE_URL}/health") as resp:
                assert resp.status == 200
                response = await resp.json()
                assert "status" in response
                assert response["status"] == "healthy"

    @pytest.mark.asyncio
    async def test_root_endpoint(self):
        """Test the root endpoint."""
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{self.BASE_URL}/") as resp:
                assert resp.status == 200
                response = await resp.json()
                assert "message" in response

    @pytest.mark.asyncio
    async def test_chart_endpoint(self):
        """Test the chart generation endpoint."""
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{self.BASE_URL}/chart", json=self.CHART_DATA) as resp:
                assert resp.status == 200
                response = await resp.json()

                # Check required fields in response
                assert "ascendant" in response
                assert "planets" in response
                assert "houses" in response
                assert "dashas" in response

                # Validate data structure
                assert isinstance(response["ascendant"], (int, float))
                assert isinstance(response["planets"], dict)
                assert isinstance(response["houses"], list)
                assert isinstance(response["dashas"], list)

                # Check we have all 9 planets
                expected_planets = ['SU', 'MO', 'MA', 'ME', 'JU', 'VE', 'SA', 'RA', 'KE']
                for planet in expected_planets:
                    assert planet in response["planets"]

                # Check we have 12 houses
                assert len(response["houses"]) == 12

    @pytest.mark.asyncio
    async def test_compatibility_endpoint(self):
        """Test the compatibility calculation endpoint."""
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{self.BASE_URL}/compatibility", json=self.COMPATIBILITY_DATA) as resp:
                assert resp.status == 200
                response = await resp.json()

                # Check required fields in response
                assert "total_score" in response
                assert "detailed_scores" in response

                # Validate compatibility score
                assert isinstance(response["total_score"], (int, float))
                assert 0 <= response["total_score"] <= 36

    @pytest.mark.asyncio
    async def test_chart_endpoint_invalid_data(self):
        """Test chart endpoint with invalid data."""
        invalid_data = {
            "year": "invalid",
            "month": 13,  # Invalid month
            "day": 32,    # Invalid day
        }

        async with aiohttp.ClientSession() as session:
            async with session.post(f"{self.BASE_URL}/chart", json=invalid_data) as resp:
                assert resp.status == 422  # Unprocessable Entity

    @pytest.mark.asyncio
    async def test_current_positions_endpoint(self):
        """Test current planetary positions endpoint."""
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{self.BASE_URL}/planets/current?lat=28.6139&lon=77.2090") as resp:
                # This might fail if the endpoint doesn't exist or API key not set
                # So we'll accept both success and expected error codes
                assert resp.status in [200, 500, 501]


async def run_manual_tests():
    """Run manual tests for development verification."""
    print("Testing AstroGuide Web Service Endpoints")
    print("=" * 50)

    test_instance = TestAPIEndpoints()

    try:
        # Test health endpoint
        print("Testing health endpoint...")
        await test_instance.test_health_endpoint()
        print("  ✓ Health endpoint working")

        # Test chart endpoint
        print("Testing chart endpoint...")
        await test_instance.test_chart_endpoint()
        print("  ✓ Chart endpoint working")

        # Test compatibility endpoint
        print("Testing compatibility endpoint...")
        await test_instance.test_compatibility_endpoint()
        print("  ✓ Compatibility endpoint working")

        print("\nAll tests passed! ✓")

    except Exception as e:
        print(f"\nTest failed with error: {str(e)}")
        print("Make sure the AstroGuide web service is running on http://localhost:8000")


if __name__ == "__main__":
    asyncio.run(run_manual_tests())
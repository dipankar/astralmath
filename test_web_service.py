#!/usr/bin/env python3
"""
Test script for the AstroGuide web service endpoints.
"""

import asyncio
import aiohttp
import json

async def test_endpoints():
    """Test the web service endpoints."""
    base_url = "http://localhost:8000"
    
    # Test data
    chart_data = {
        "year": 1990,
        "month": 5,
        "day": 15,
        "hour": 14,
        "minute": 30,
        "latitude": 28.6139,
        "longitude": 77.2090,
        "timezone": "Asia/Kolkata"
    }
    
    compatibility_data = {
        "person1": chart_data,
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
    
    async with aiohttp.ClientSession() as session:
        try:
            # Test root endpoint
            print("Testing root endpoint...")
            async with session.get(f"{base_url}/") as resp:
                print(f"  Status: {resp.status}")
                response = await resp.json()
                print(f"  Response: {response}")
            
            # Test health endpoint
            print("\nTesting health endpoint...")
            async with session.get(f"{base_url}/health") as resp:
                print(f"  Status: {resp.status}")
                response = await resp.json()
                print(f"  Response: {response}")
            
            # Test chart endpoint
            print("\nTesting chart endpoint...")
            async with session.post(f"{base_url}/chart", json=chart_data) as resp:
                print(f"  Status: {resp.status}")
                if resp.status == 200:
                    response = await resp.json()
                    print(f"  Chart generated successfully")
                    print(f"  Ascendant: {response['ascendant']}")
                    print(f"  Number of planets: {len(response['planets'])}")
                    print(f"  Number of houses: {len(response['houses'])}")
                    print(f"  Number of dashas: {len(response['dashas'])}")
                else:
                    error_text = await resp.text()
                    print(f"  Error: {error_text}")
            
            # Test compatibility endpoint
            print("\nTesting compatibility endpoint...")
            async with session.post(f"{base_url}/compatibility", json=compatibility_data) as resp:
                print(f"  Status: {resp.status}")
                if resp.status == 200:
                    response = await resp.json()
                    print(f"  Compatibility calculated successfully")
                    print(f"  Score: {response['score']}")
                    print(f"  Description: {response['description']}")
                else:
                    error_text = await resp.text()
                    print(f"  Error: {error_text}")
                    
        except Exception as e:
            print(f"Error connecting to web service: {str(e)}")

if __name__ == "__main__":
    asyncio.run(test_endpoints())

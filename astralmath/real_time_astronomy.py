import requests
from datetime import datetime

class RealTimeAstronomy:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.astronomyapi.com/api/v2"

    def get_planet_positions(self, lat, lon):
        endpoint = f"{self.base_url}/bodies"
        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }
        params = {
            "latitude": lat,
            "longitude": lon,
            "elevation": 0,
            "from_date": datetime.utcnow().strftime("%Y-%m-%d"),
            "to_date": datetime.utcnow().strftime("%Y-%m-%d"),
            "time": datetime.utcnow().strftime("%H:%M:%S")
        }
        
        response = requests.get(endpoint, headers=headers, params=params)
        
        if response.status_code == 200:
            data = response.json()
            planet_positions = {}
            for body in data['data']['table']['rows']:
                name = body['entry']['name']
                ra = float(body['cells'][0]['position']['equatorial']['right_ascension']['hours']) * 15  # Convert hours to degrees
                dec = float(body['cells'][0]['position']['equatorial']['declination']['degrees'])
                planet_positions[name] = {'ra': ra, 'dec': dec}
            return planet_positions
        else:
            raise Exception(f"API request failed with status code {response.status_code}")
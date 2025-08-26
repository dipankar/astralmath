from .jaimini import JaiminiChart
from .real_time_astronomy import RealTimeAstronomy
import swisseph as swe
from datetime import datetime
from .planets import Planet
from .houses import House
from .nakshatras import Nakshatra
from .aspects import calculate_aspects
from .dashas import calculate_dashas
from .yoga import check_advanced_yogas, find_yogas
from .utils import calculate_ayanamsa, calculate_shadbala
from .interpretation import calculate_vimshottari_dasha, get_detailed_planet_interpretation, calculate_transits, calculate_ashtakavarga, calculate_sarvatobhadra_chakra, interpret_transits
from .llm_interface import VedicAstrologyExpert

class VedicChart:
    def __init__(self, date, lat, lon, timezone,use_real_time=False, astronomy_api_key=None):
        self.date = date
        self.lat = lat
        self.lon = lon
        self.timezone = timezone
        self.ayanamsa = calculate_ayanamsa(date)
        self.planets = self._calculate_planets()
        self.houses = self._calculate_houses()
        self.ascendant = self._calculate_ascendant()
        self._assign_planets_to_houses()
        self.aspects = calculate_aspects(self.planets)
        self.dashas = calculate_dashas(self.planets['MO'].longitude)
        self.yogas = find_yogas(self)
        self.shadbala = calculate_shadbala(self)
        self.advanced_yogas = check_advanced_yogas(self)
        self.vimshottari_dasha = calculate_vimshottari_dasha(self.planets['MO'].longitude, date)
        self.ashtakavarga = calculate_ashtakavarga(self)
        self.sarvatobhadra_chakra = calculate_sarvatobhadra_chakra(self)
        self.jaimini_chart = JaiminiChart(self)
        
        if use_real_time and astronomy_api_key:
            self.real_time_astronomy = RealTimeAstronomy(astronomy_api_key)
            self.update_with_real_time_data(lat, lon)

    def update_with_real_time_data(self, lat, lon):
        real_time_positions = self.real_time_astronomy.get_planet_positions(lat, lon)
        for planet_name, position in real_time_positions.items():
            if planet_name.upper() in self.planets:
                # Convert RA and Dec to ecliptic longitude (simplified)
                ecliptic_long = self.ra_dec_to_ecliptic_long(position['ra'], position['dec'])
                self.planets[planet_name.upper()].longitude = ecliptic_long

    @staticmethod
    def ra_dec_to_ecliptic_long(ra, dec):
        # This is a simplified conversion and not accurate for all cases
        # For a precise conversion, you'd need to use more complex astronomical calculations
        ecliptic_long = (ra + 180) % 360
        return ecliptic_long

    def get_jaimini_analysis(self):
        analysis = {
            "Chara Karakas": self.jaimini_chart.chara_karakas,
            "Pada Lagna": self.jaimini_chart.pada_lagna,
            "Upapada Lagna": self.jaimini_chart.upapada_lagna
        }
        return analysis

    def get_detailed_interpretations(self):
        interpretations = {}
        for planet in self.planets.values():
            interpretations[planet.name] = get_detailed_planet_interpretation(planet, self)
        return interpretations

    def calculate_future_transits(self, future_date):
        transits = calculate_transits(self, future_date)
        return interpret_transits(self, transits)
    
    def _calculate_planets(self):
        planets = {}
        jd = swe.julday(self.date.year, self.date.month, self.date.day, 
                        self.date.hour + self.date.minute/60.0)
        
        # Correct planet mappings for Swiss Ephemeris
        planet_mappings = {
            'SU': swe.SUN, 'MO': swe.MOON, 'MA': swe.MARS, 
            'ME': swe.MERCURY, 'JU': swe.JUPITER, 'VE': swe.VENUS, 
            'SA': swe.SATURN, 'RA': swe.MEAN_NODE, 'KE': swe.MEAN_NODE
        }
        
        for planet, swe_planet in planet_mappings.items():
            if planet == 'KE':  # Special case for Ketu
                rahu_long = swe.calc_ut(jd, swe.MEAN_NODE)[0][0]
                longitude = (rahu_long + 180) % 360  # Ketu is 180 degrees from Rahu
            else:
                longitude = swe.calc_ut(jd, swe_planet)[0][0]
            
            longitude = (longitude - self.ayanamsa + 360) % 360
            planets[planet] = Planet(planet, longitude)
        
        return planets

    def _calculate_houses(self):
        houses = {}
        jd = swe.julday(self.date.year, self.date.month, self.date.day, 
                        self.date.hour + self.date.minute/60.0)
        
        # Calculate house cusps
        hsys = b'P'  # Placidus house system
        houses_long = swe.houses(jd, self.lat, self.lon, hsys)[0]
        
        for i in range(12):
            longitude = (houses_long[i] - self.ayanamsa + 360) % 360
            houses[i+1] = House(i+1, longitude)
        
        return houses

    def _calculate_ascendant(self):
        jd = swe.julday(self.date.year, self.date.month, self.date.day, 
                        self.date.hour + self.date.minute/60.0)
        
        hsys = b'P'  # Placidus house system
        ascendant = swe.houses(jd, self.lat, self.lon, hsys)[1][0]
        ascendant = (ascendant - self.ayanamsa + 360) % 360
        
        return ascendant

    def _assign_planets_to_houses(self):
        for planet in self.planets.values():
            for i in range(1, 13):
                current_house = self.houses[i]
                next_house = self.houses[1 if i == 12 else i + 1]
                if current_house.contains(planet.longitude, next_house.longitude):
                    planet.house = current_house.number
                    current_house.planets.append(planet)
                    break
    
    def get_expert_interpretation(self, expert_personality, query):
        """
        Get an expert interpretation of the chart based on a specific query.
        
        :param expert_personality: A dictionary containing the expert's personality details
        :param query: The user's query about the chart
        :return: The expert's interpretation as a string
        """
        expert = VedicAstrologyExpert(expert_personality)
        return expert.get_interpretation(self, query)

    def prepare_chart_data(self):
        """
        Prepare chart data in a format suitable for the LLM expert system.
        
        :return: A dictionary containing relevant chart data
        """
        return {
            "ascendant": self.ascendant,
            "planets": {p.name: {"sign": p.sign, "house": p.house, "nakshatra": p.nakshatra.name} for p in self.planets.values()},
            "houses": {h.number: {"sign": h.sign, "planets": [p.name for p in h.planets]} for h in self.houses.values()},
            "aspects": [f"{a.planet1.name} {a.aspect_type} {a.planet2.name}" for a in self.aspects],
            "dashas": [f"{d['planet']} from {d['start']} to {d['end']}" for d in self.vimshottari_dasha[:3]],
            "yogas": [f"{y['name']}: {y['description']}" for y in self.advanced_yogas],  # Updated this line
            "ashtakavarga": self.ashtakavarga,
            "sarvatobhadra_chakra": self.sarvatobhadra_chakra
        }
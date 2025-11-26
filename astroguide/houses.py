from .data.zodiac import get_sign_from_longitude, get_sign_name, get_sign_ruler


class House:
    def __init__(self, number, longitude):
        self.number = number
        self.longitude = longitude
        self.sign = get_sign_from_longitude(longitude)
        self.planets = []

    def contains(self, longitude, next_house_longitude):
        """
        Check if a given longitude is contained within this house.

        :param longitude: The longitude to check
        :param next_house_longitude: The longitude of the next house
        :return: True if the longitude is in this house, False otherwise
        """
        if self.longitude < next_house_longitude:
            return self.longitude <= longitude < next_house_longitude
        else:  # House spans over 0°
            return self.longitude <= longitude or longitude < next_house_longitude

    def add_planet(self, planet):
        """
        Add a planet to this house.

        Args:
            planet: Planet object to add
        """
        if planet not in self.planets:
            self.planets.append(planet)
            planet.house = self.number

    def get_planets(self):
        """
        Get all planets in this house.

        Returns:
            list: List of Planet objects
        """
        return self.planets

    def get_planet_names(self):
        """
        Get names of all planets in this house.

        Returns:
            list: List of planet name codes
        """
        return [p.name for p in self.planets]

    def has_planet(self, planet_name):
        """
        Check if a specific planet is in this house.

        Args:
            planet_name: Planet code (e.g., 'SU', 'MO')

        Returns:
            bool: True if planet is in this house
        """
        return planet_name in self.get_planet_names()

    def get_sign_name(self):
        """Get the name of the zodiac sign on this house cusp."""
        return get_sign_name(self.sign)

    def get_lord(self):
        """
        Get the ruling planet (lord) of this house.

        Returns:
            str: Planet code of house lord
        """
        return get_sign_ruler(self.sign)

    def is_angular(self):
        """
        Check if this is an angular house (1, 4, 7, 10).

        Angular houses are considered strong in Vedic astrology.

        Returns:
            bool: True if angular house
        """
        return self.number in [1, 4, 7, 10]

    def is_succedent(self):
        """
        Check if this is a succedent house (2, 5, 8, 11).

        Returns:
            bool: True if succedent house
        """
        return self.number in [2, 5, 8, 11]

    def is_cadent(self):
        """
        Check if this is a cadent house (3, 6, 9, 12).

        Returns:
            bool: True if cadent house
        """
        return self.number in [3, 6, 9, 12]

    def is_trikona(self):
        """
        Check if this is a trikona (trine) house (1, 5, 9).

        Trikonas are considered very auspicious in Vedic astrology.

        Returns:
            bool: True if trikona house
        """
        return self.number in [1, 5, 9]

    def is_kendra(self):
        """
        Check if this is a kendra (angular) house (1, 4, 7, 10).

        Same as is_angular(), using traditional Vedic term.

        Returns:
            bool: True if kendra house
        """
        return self.is_angular()

    def is_dusthana(self):
        """
        Check if this is a dusthana (difficult) house (6, 8, 12).

        Dusthanas are considered challenging houses in Vedic astrology.

        Returns:
            bool: True if dusthana house
        """
        return self.number in [6, 8, 12]

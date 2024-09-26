
class House:
    def __init__(self, number, longitude):
        self.number = number
        self.longitude = longitude
        self.sign = self._calculate_sign()
        self.planets = []

    def _calculate_sign(self):
        return int(self.longitude / 30) + 1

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

from .data.nakshatras_data import get_nakshatra_info

class Nakshatra:
    def __init__(self, longitude):
        self.longitude = longitude
        self.index = int(longitude / (360/27))

        # Get data from centralized source
        nakshatra_data = get_nakshatra_info(self.index)
        self.name = nakshatra_data['name']
        self.ruler = nakshatra_data['ruler']
        self.quality = nakshatra_data['quality']
        self.pada = int((longitude % (360/27)) / (360/108)) + 1

    def interpret(self):
        return f"This Nakshatra is {self.name}, ruled by {self.ruler}. It is characterized as {self.quality}. " \
               f"The specific Pada is {self.pada}, which influences the expression of this Nakshatra's qualities."

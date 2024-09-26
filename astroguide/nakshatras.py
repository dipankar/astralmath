class Nakshatra:
    NAKSHATRAS = [
        "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra", "Punarvasu", "Pushya", "Ashlesha",
        "Magha", "Purva Phalguni", "Uttara Phalguni", "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha",
        "Mula", "Purva Ashadha", "Uttara Ashadha", "Shravana", "Dhanishta", "Shatabhisha", "Purva Bhadrapada",
        "Uttara Bhadrapada", "Revati"
    ]
    RULERS = [
        "KE", "VE", "SU", "MO", "MA", "RA", "JU", "SA", "ME",
        "KE", "VE", "SU", "MO", "MA", "RA", "JU", "SA", "ME",
        "KE", "VE", "SU", "MO", "MA", "RA", "JU", "SA", "ME"
    ]
    QUALITIES = [
        "swift", "fierce", "mixed", "fixed", "soft", "sharp", "movable", "dull", "mixed",
        "fierce", "movable", "fixed", "light", "bright", "movable", "fixed", "delightful", "firm",
        "harsh", "dull", "sharp", "moving", "steady", "sharp", "fierce", "delightful", "swift"
    ]

    def __init__(self, longitude):
        self.longitude = longitude
        self.index = self._calculate_index()
        self.name = self.NAKSHATRAS[self.index]
        self.ruler = self.RULERS[self.index]
        self.quality = self.QUALITIES[self.index]
        self.pada = self._calculate_pada()

    def _calculate_index(self):
        return int(self.longitude / (360/27))

    def _calculate_pada(self):
        return int((self.longitude % (360/27)) / (360/108)) + 1

    def interpret(self):
        return f"This Nakshatra is {self.name}, ruled by {self.ruler}. It is characterized as {self.quality}. " \
               f"The specific Pada is {self.pada}, which influences the expression of this Nakshatra's qualities."

from .nakshatras import Nakshatra

class Planet:
    def __init__(self, name, longitude):
        self.name = name
        self.longitude = longitude
        self.sign = self._calculate_sign()
        self.nakshatra = Nakshatra(self.longitude)
        self.house = None

    def _calculate_sign(self):
        return int(self.longitude / 30) + 1
    
    def get_moolatrikona_sign(self):
        moolatrikona_signs = {
            'SU': 5, 'MO': 2, 'MA': 1, 'ME': 6, 'JU': 9, 'VE': 7, 'SA': 10, 'RA': 11, 'KE': 3
        }
        return moolatrikona_signs.get(self.name, 1)
    
    def get_exaltation_sign(self):
        exaltation_signs = {
            'SU': 1, 'MO': 2, 'MA': 10, 'ME': 6, 'JU': 4, 'VE': 12, 'SA': 7, 'RA': 3, 'KE': 9
        }
        return exaltation_signs.get(self.name, 1)
    
    def get_own_sign(self):
        own_signs = {
            'SU': 5, 'MO': 4, 'MA': [1, 8], 'ME': [3, 6], 'JU': [9, 12], 'VE': [2, 7], 'SA': [10, 11], 'RA': 11, 'KE': 3
        }
        return own_signs.get(self.name, [1])[0] if isinstance(own_signs.get(self.name), list) else own_signs.get(self.name, 1)
    
    def get_debilitation_sign(self):
        debilitation_signs = {
            'SU': 7, 'MO': 8, 'MA': 4, 'ME': 12, 'JU': 10, 'VE': 6, 'SA': 1, 'RA': 9, 'KE': 3
        }
        return debilitation_signs.get(self.name, 1)

from .nakshatras import Nakshatra
from .data.zodiac import (
    get_sign_from_longitude,
    get_sign_name,
    get_sign_ruler,
    EXALTATION_SIGNS,
    DEBILITATION_SIGNS,
    MOOLATRIKONA_SIGNS,
    OWN_SIGNS
)

class Planet:
    def __init__(self, name, longitude):
        self.name = name
        self.longitude = longitude
        self.sign = get_sign_from_longitude(longitude)
        self.nakshatra = Nakshatra(self.longitude)
        self.house = None

    def get_moolatrikona_sign(self):
        """Get the moolatrikona sign for this planet."""
        return MOOLATRIKONA_SIGNS.get(self.name, 1)

    def get_exaltation_sign(self):
        """Get the exaltation sign for this planet."""
        return EXALTATION_SIGNS.get(self.name, 1)

    def get_own_sign(self):
        """Get the own sign for this planet."""
        own = OWN_SIGNS.get(self.name, [1])
        return own[0] if isinstance(own, list) else own

    def get_debilitation_sign(self):
        """Get the debilitation sign for this planet."""
        return DEBILITATION_SIGNS.get(self.name, 1)

    def get_sign_name(self):
        """Get the name of the zodiac sign this planet is in."""
        return get_sign_name(self.sign)

    def get_sign_ruler(self):
        """Get the ruling planet of the sign this planet is in."""
        return get_sign_ruler(self.sign)

    def get_dignity(self):
        """
        Get the dignity status of this planet in its current sign.

        Returns:
            str: One of 'exalted', 'moolatrikona', 'own', 'debilitated', or 'neutral'
        """
        if self.sign == self.get_exaltation_sign():
            return 'exalted'
        elif self.sign == self.get_moolatrikona_sign():
            return 'moolatrikona'
        elif self.sign == self.get_own_sign():
            return 'own'
        elif self.sign == self.get_debilitation_sign():
            return 'debilitated'
        else:
            return 'neutral'

    def is_benefic(self):
        """
        Check if this planet is a natural benefic.

        Returns:
            bool: True if planet is benefic (Jupiter, Venus, Mercury, Moon)
        """
        return self.name in ['JU', 'VE', 'ME', 'MO']

    def is_malefic(self):
        """
        Check if this planet is a natural malefic.

        Returns:
            bool: True if planet is malefic (Saturn, Mars, Sun, Rahu, Ketu)
        """
        return self.name in ['SA', 'MA', 'SU', 'RA', 'KE']

    def is_exalted(self):
        """Check if planet is in exaltation."""
        return self.sign == self.get_exaltation_sign()

    def is_debilitated(self):
        """Check if planet is in debilitation."""
        return self.sign == self.get_debilitation_sign()

    def is_in_own_sign(self):
        """Check if planet is in its own sign."""
        own_signs = OWN_SIGNS.get(self.name, [])
        if not isinstance(own_signs, list):
            own_signs = [own_signs]
        return self.sign in own_signs

    def is_strong(self):
        """
        Determine if planet is strong based on dignity.

        Returns:
            bool: True if exalted, in moolatrikona, or in own sign
        """
        dignity = self.get_dignity()
        return dignity in ['exalted', 'moolatrikona', 'own']

    def get_degree_in_sign(self):
        """
        Get the degree position within the current sign (0-30).

        Returns:
            float: Degrees within sign (0.0 to 29.999...)
        """
        return self.longitude % 30

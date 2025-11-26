"""
Zodiac sign data and utilities.

Contains all zodiac-related constants including sign names, rulers,
and planetary dignities (exaltation, debilitation, moolatrikona, own signs).
"""

# Zodiac sign names (1-12)
SIGN_NAMES = {
    1: "Aries", 2: "Taurus", 3: "Gemini", 4: "Cancer",
    5: "Leo", 6: "Virgo", 7: "Libra", 8: "Scorpio",
    9: "Sagittarius", 10: "Capricorn", 11: "Aquarius", 12: "Pisces"
}

# Sign rulers - which planet rules each sign
SIGN_RULERS = {
    1: 'MA',  # Aries - Mars
    2: 'VE',  # Taurus - Venus
    3: 'ME',  # Gemini - Mercury
    4: 'MO',  # Cancer - Moon
    5: 'SU',  # Leo - Sun
    6: 'ME',  # Virgo - Mercury
    7: 'VE',  # Libra - Venus
    8: 'MA',  # Scorpio - Mars
    9: 'JU',  # Sagittarius - Jupiter
    10: 'SA', # Capricorn - Saturn
    11: 'SA', # Aquarius - Saturn
    12: 'JU'  # Pisces - Jupiter
}

# Exaltation signs - where each planet is exalted
EXALTATION_SIGNS = {
    'SU': 1,  # Sun exalted in Aries
    'MO': 2,  # Moon exalted in Taurus
    'MA': 10, # Mars exalted in Capricorn
    'ME': 6,  # Mercury exalted in Virgo
    'JU': 4,  # Jupiter exalted in Cancer
    'VE': 12, # Venus exalted in Pisces
    'SA': 7,  # Saturn exalted in Libra
    'RA': 3,  # Rahu exalted in Gemini
    'KE': 9   # Ketu exalted in Sagittarius
}

# Debilitation signs - where each planet is debilitated (opposite of exaltation)
DEBILITATION_SIGNS = {
    'SU': 7,  # Sun debilitated in Libra
    'MO': 8,  # Moon debilitated in Scorpio
    'MA': 4,  # Mars debilitated in Cancer
    'ME': 12, # Mercury debilitated in Pisces
    'JU': 10, # Jupiter debilitated in Capricorn
    'VE': 6,  # Venus debilitated in Virgo
    'SA': 1,  # Saturn debilitated in Aries
    'RA': 9,  # Rahu debilitated in Sagittarius
    'KE': 3   # Ketu debilitated in Gemini
}

# Moolatrikona signs - where planet has special dignity
MOOLATRIKONA_SIGNS = {
    'SU': 5,  # Sun's moolatrikona in Leo
    'MO': 2,  # Moon's moolatrikona in Taurus
    'MA': 1,  # Mars's moolatrikona in Aries
    'ME': 6,  # Mercury's moolatrikona in Virgo
    'JU': 9,  # Jupiter's moolatrikona in Sagittarius
    'VE': 7,  # Venus's moolatrikona in Libra
    'SA': 10, # Saturn's moolatrikona in Capricorn
    'RA': 11, # Rahu's moolatrikona in Aquarius
    'KE': 3   # Ketu's moolatrikona in Gemini
}

# Own signs - signs ruled by the planet (can be multiple)
OWN_SIGNS = {
    'SU': [5],      # Sun rules Leo
    'MO': [4],      # Moon rules Cancer
    'MA': [1, 8],   # Mars rules Aries and Scorpio
    'ME': [3, 6],   # Mercury rules Gemini and Virgo
    'JU': [9, 12],  # Jupiter rules Sagittarius and Pisces
    'VE': [2, 7],   # Venus rules Taurus and Libra
    'SA': [10, 11], # Saturn rules Capricorn and Aquarius
    'RA': [11],     # Rahu co-rules Aquarius
    'KE': [3]       # Ketu co-rules Gemini (some systems)
}

def get_sign_from_longitude(longitude: float) -> int:
    """
    Calculate zodiac sign number (1-12) from ecliptic longitude.

    Args:
        longitude: Ecliptic longitude in degrees (0-360)

    Returns:
        Sign number (1=Aries, 2=Taurus, ..., 12=Pisces)
    """
    return int(longitude / 30) + 1

def get_sign_name(sign_number: int) -> str:
    """
    Get the name of a zodiac sign from its number.

    Args:
        sign_number: Sign number (1-12)

    Returns:
        Sign name (e.g., "Aries", "Taurus", etc.)
    """
    return SIGN_NAMES.get(sign_number, "Unknown")

def get_sign_ruler(sign_number: int) -> str:
    """
    Get the ruling planet of a zodiac sign.

    Args:
        sign_number: Sign number (1-12)

    Returns:
        Planet code (e.g., 'MA', 'VE', 'ME', etc.)
    """
    return SIGN_RULERS.get(sign_number, 'SU')

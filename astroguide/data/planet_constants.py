"""
Planet-related constants and reference data.

Contains planetary attributes including:
- Dasha periods and order
- Jaimini karakas
- Compatibility calculation data (varna, vasya, yoni)
"""

# Planet names (full names)
PLANET_NAMES = {
    'SU': 'Sun',
    'MO': 'Moon',
    'MA': 'Mars',
    'ME': 'Mercury',
    'JU': 'Jupiter',
    'VE': 'Venus',
    'SA': 'Saturn',
    'RA': 'Rahu',
    'KE': 'Ketu'
}

# Vimshottari Dasha years for each planet
DASHA_YEARS = {
    'KE': 7,
    'VE': 20,
    'SU': 6,
    'MO': 10,
    'MA': 7,
    'RA': 18,
    'JU': 16,
    'SA': 19,
    'ME': 17
}

# Vimshottari Dasha order (120 year cycle)
DASHA_ORDER = ['KE', 'VE', 'SU', 'MO', 'MA', 'RA', 'JU', 'SA', 'ME']

# Jaimini Karaka names (in order of planetary longitude)
KARAKA_NAMES = [
    'Atmakaraka',      # Self
    'Amatyakaraka',    # Career/advisor
    'Bhratrukaraka',   # Siblings
    'Matrukaraka',     # Mother
    'Pitrukaraka',     # Father
    'Putrakaraka',     # Children
    'Gnatikaraka'      # Relatives
]

# Varna (caste/class) for each zodiac sign - used in compatibility
VARNA_MAP = {
    1: 'Kshatriya',  # Aries - Warrior
    2: 'Vaishya',    # Taurus - Merchant
    3: 'Vaishya',    # Gemini - Merchant
    4: 'Brahmin',    # Cancer - Priest
    5: 'Kshatriya',  # Leo - Warrior
    6: 'Vaishya',    # Virgo - Merchant
    7: 'Vaishya',    # Libra - Merchant
    8: 'Kshatriya',  # Scorpio - Warrior
    9: 'Brahmin',    # Sagittarius - Priest
    10: 'Vaishya',   # Capricorn - Merchant
    11: 'Shudra',    # Aquarius - Servant
    12: 'Brahmin'    # Pisces - Priest
}

# Varna hierarchy for compatibility calculations
VARNA_ORDER = {
    'Brahmin': 3,
    'Kshatriya': 2,
    'Vaishya': 1,
    'Shudra': 0
}

# Vasya (dominance) groups for compatibility
# Signs in the same group are compatible
VASYA_GROUPS = [
    ['Aries', 'Leo'],
    ['Cancer', 'Scorpio'],
    ['Gemini', 'Libra'],
    ['Taurus', 'Capricorn'],
    ['Virgo', 'Aquarius', 'Pisces']
]

# Yoni (animal nature) for each nakshatra - used in compatibility
# Pattern repeats with 14 animals for 27 nakshatras
YONI_ANIMALS = [
    'Horse',     # 0, 14
    'Elephant',  # 1
    'Sheep',     # 2
    'Snake',     # 3
    'Dog',       # 4
    'Cat',       # 5
    'Rat',       # 6
    'Cow',       # 7
    'Buffalo',   # 8
    'Tiger',     # 9
    'Hare',      # 10
    'Monkey',    # 11
    'Mongoose',  # 12
    'Lion'       # 13
]

def get_yoni_for_nakshatra(nakshatra_index: int) -> str:
    """
    Get the yoni (animal nature) for a nakshatra.

    Args:
        nakshatra_index: Index of nakshatra (0-26)

    Returns:
        Name of the yoni animal
    """
    return YONI_ANIMALS[nakshatra_index % 14]

def get_varna_for_sign(sign_number: int) -> str:
    """
    Get the varna (caste/class) for a zodiac sign.

    Args:
        sign_number: Sign number (1-12)

    Returns:
        Varna name
    """
    return VARNA_MAP.get(sign_number, 'Vaishya')

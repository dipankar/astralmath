"""
Nakshatra (Lunar Mansion) data.

Contains structured data for all 27 nakshatras including their
names, ruling planets, qualities, and other attributes.
"""

# Structured nakshatra data
NAKSHATRAS = [
    {"index": 0, "name": "Ashwini", "ruler": "KE", "quality": "swift"},
    {"index": 1, "name": "Bharani", "ruler": "VE", "quality": "fierce"},
    {"index": 2, "name": "Krittika", "ruler": "SU", "quality": "mixed"},
    {"index": 3, "name": "Rohini", "ruler": "MO", "quality": "fixed"},
    {"index": 4, "name": "Mrigashira", "ruler": "MA", "quality": "soft"},
    {"index": 5, "name": "Ardra", "ruler": "RA", "quality": "sharp"},
    {"index": 6, "name": "Punarvasu", "ruler": "JU", "quality": "movable"},
    {"index": 7, "name": "Pushya", "ruler": "SA", "quality": "dull"},
    {"index": 8, "name": "Ashlesha", "ruler": "ME", "quality": "mixed"},
    {"index": 9, "name": "Magha", "ruler": "KE", "quality": "fierce"},
    {"index": 10, "name": "Purva Phalguni", "ruler": "VE", "quality": "movable"},
    {"index": 11, "name": "Uttara Phalguni", "ruler": "SU", "quality": "fixed"},
    {"index": 12, "name": "Hasta", "ruler": "MO", "quality": "light"},
    {"index": 13, "name": "Chitra", "ruler": "MA", "quality": "bright"},
    {"index": 14, "name": "Swati", "ruler": "RA", "quality": "movable"},
    {"index": 15, "name": "Vishakha", "ruler": "JU", "quality": "fixed"},
    {"index": 16, "name": "Anuradha", "ruler": "SA", "quality": "delightful"},
    {"index": 17, "name": "Jyeshtha", "ruler": "ME", "quality": "firm"},
    {"index": 18, "name": "Mula", "ruler": "KE", "quality": "harsh"},
    {"index": 19, "name": "Purva Ashadha", "ruler": "VE", "quality": "dull"},
    {"index": 20, "name": "Uttara Ashadha", "ruler": "SU", "quality": "sharp"},
    {"index": 21, "name": "Shravana", "ruler": "MO", "quality": "moving"},
    {"index": 22, "name": "Dhanishta", "ruler": "MA", "quality": "steady"},
    {"index": 23, "name": "Shatabhisha", "ruler": "RA", "quality": "sharp"},
    {"index": 24, "name": "Purva Bhadrapada", "ruler": "JU", "quality": "fierce"},
    {"index": 25, "name": "Uttara Bhadrapada", "ruler": "SA", "quality": "delightful"},
    {"index": 26, "name": "Revati", "ruler": "ME", "quality": "swift"}
]

def get_nakshatra_info(index: int) -> dict:
    """
    Get nakshatra information by index.

    Args:
        index: Nakshatra index (0-26)

    Returns:
        Dictionary with nakshatra data

    Raises:
        IndexError: If index is out of range
    """
    if 0 <= index < len(NAKSHATRAS):
        return NAKSHATRAS[index]
    raise IndexError(f"Nakshatra index {index} out of range (0-26)")

def get_nakshatra_from_longitude(longitude: float) -> dict:
    """
    Calculate nakshatra from ecliptic longitude.

    Args:
        longitude: Ecliptic longitude in degrees (0-360)

    Returns:
        Dictionary with nakshatra data including calculated pada
    """
    index = int(longitude / (360/27))
    nakshatra = get_nakshatra_info(index)

    # Calculate pada (1-4)
    pada = int((longitude % (360/27)) / (360/108)) + 1

    return {
        **nakshatra,
        "pada": pada,
        "longitude": longitude
    }

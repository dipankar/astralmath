import swisseph as swe
from datetime import datetime

def calculate_ayanamsa(date):
    """
    Calculate the ayanamsa (precession of the equinoxes) for a given date.
    Uses the Lahiri ayanamsa, which is standard in Vedic astrology.
    
    :param date: A datetime object representing the date and time
    :return: The ayanamsa value in degrees
    """
    # Convert datetime to Julian day
    jd = swe.julday(date.year, date.month, date.day, date.hour + date.minute/60.0 + date.second/3600.0)
    
    # Set ayanamsa mode to Lahiri
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    
    # Get ayanamsa value
    ayanamsa = swe.get_ayanamsa(jd)
    
    return ayanamsa

def get_sign_name(sign_number):
    """
    Get the name of a zodiac sign based on its number (1-12).
    
    :param sign_number: Integer representing the sign (1 for Aries, 2 for Taurus, etc.)
    :return: String name of the sign
    """
    signs = [
        "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
        "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
    ]
    return signs[(sign_number - 1) % 12]

def get_house_signification(house_num):
    """
    Get the general signification of a house in Vedic astrology.
    
    :param house_num: Integer representing the house number (1-12)
    :return: String description of the house's signification
    """
    significations = {
        1: "self, personality, and physical body",
        2: "wealth, family, and speech",
        3: "siblings, courage, and communication",
        4: "mother, home, and emotions",
        5: "children, creativity, and romance",
        6: "health, debts, and enemies",
        7: "spouse, partnerships, and business",
        8: "longevity, obstacles, and hidden things",
        9: "fortune, higher education, and spirituality",
        10: "career, status, and authority",
        11: "income, friendships, and aspirations",
        12: "losses, expenses, and spiritual liberation"
    }
    return significations.get(house_num, "various areas of life")

def calculate_julian_day(date):
    """
    Calculate the Julian day for a given date.
    
    :param date: A datetime object
    :return: The Julian day as a float
    """
    return swe.julday(date.year, date.month, date.day, date.hour + date.minute/60.0 + date.second/3600.0)

def julian_day_to_datetime(jd):
    """
    Convert a Julian day to a datetime object.
    
    :param jd: Julian day as a float
    :return: A datetime object
    """
    dt = swe.jdut1_to_date(jd)
    return datetime(dt[0], dt[1], dt[2], dt[3], dt[4], int(dt[5]))

def calculate_shadbala(chart):
    shadbala = {}
    for planet in chart.planets.values():
        # This is a simplified Shadbala calculation
        sthana_bala = calculate_sthana_bala(planet, chart)
        dik_bala = calculate_dik_bala(planet)
        kala_bala = calculate_kala_bala(planet, chart)
        
        total_shadbala = sthana_bala + dik_bala + kala_bala
        shadbala[planet.name] = total_shadbala
    
    return shadbala

def calculate_sthana_bala(planet, chart):
    # Simplified Sthana Bala calculation
    if planet.sign == planet.get_moolatrikona_sign():
        return 30
    elif planet.sign == planet.get_exaltation_sign():
        return 20
    elif planet.sign == planet.get_own_sign():
        return 15
    elif planet.sign == planet.get_debilitation_sign():
        return 5
    else:
        return 10

def calculate_dik_bala(planet):
    # Simplified Dik Bala calculation
    cardinal_directions = {
        'SU': 4, 'MO': 1, 'MA': 2, 'ME': 1, 'JU': 1, 'VE': 3, 'SA': 2
    }
    return cardinal_directions.get(planet.name, 0) * 5

def calculate_kala_bala(planet, chart):
    # Simplified Kala Bala calculation
    hora_lord = get_hora_lord(chart.ascendant)
    if planet.name == hora_lord:
        return 15
    else:
        return 5

def get_hora_lord(ascendant):
    hora = (int(ascendant / 15) % 2)
    return 'SU' if hora == 0 else 'MO'
"""
Shadbala (planetary strength) calculations.

Shadbala is a six-fold system for calculating planetary strength
in Vedic astrology.
"""


def calculate_shadbala(chart):
    """
    Calculate Shadbala (six-fold strength) for all planets.

    This is a simplified calculation focusing on main components:
    - Sthana Bala (positional strength)
    - Dik Bala (directional strength)
    - Kala Bala (temporal strength)

    Args:
        chart: VedicChart object

    Returns:
        Dictionary mapping planet codes to strength scores
    """
    shadbala = {}
    for planet in chart.planets.values():
        sthana_bala = calculate_sthana_bala(planet, chart)
        dik_bala = calculate_dik_bala(planet)
        kala_bala = calculate_kala_bala(planet, chart)

        total_shadbala = sthana_bala + dik_bala + kala_bala
        shadbala[planet.name] = total_shadbala

    return shadbala


def calculate_sthana_bala(planet, chart):
    """
    Calculate Sthana Bala (positional strength).

    Based on planet's dignity in its current sign.

    Args:
        planet: Planet object
        chart: VedicChart object

    Returns:
        Sthana bala score
    """
    if planet.sign == planet.get_moolatrikona_sign():
        return 30  # Moolatrikona - highest dignity
    elif planet.sign == planet.get_exaltation_sign():
        return 20  # Exaltation
    elif planet.sign == planet.get_own_sign():
        return 15  # Own sign
    elif planet.sign == planet.get_debilitation_sign():
        return 5   # Debilitation - lowest
    else:
        return 10  # Neutral


def calculate_dik_bala(planet):
    """
    Calculate Dik Bala (directional strength).

    Each planet has maximum strength in a specific direction/house.

    Args:
        planet: Planet object

    Returns:
        Dik bala score
    """
    # Cardinal directions mapping (simplified)
    # 1=East, 2=South, 3=West, 4=North
    cardinal_directions = {
        'SU': 4,  # Sun strong in 10th (North)
        'MO': 1,  # Moon strong in 4th (East)
        'MA': 2,  # Mars strong in 10th (South)
        'ME': 1,  # Mercury strong in 1st (East)
        'JU': 1,  # Jupiter strong in 1st (East)
        'VE': 3,  # Venus strong in 4th (West)
        'SA': 2   # Saturn strong in 7th (South)
    }
    return cardinal_directions.get(planet.name, 0) * 5


def calculate_kala_bala(planet, chart):
    """
    Calculate Kala Bala (temporal strength).

    Based on time-related factors including hora lord.

    Args:
        planet: Planet object
        chart: VedicChart object

    Returns:
        Kala bala score
    """
    hora_lord = get_hora_lord(chart.ascendant)
    if planet.name == hora_lord:
        return 15  # Planet rules current hora
    else:
        return 5   # Planet doesn't rule hora


def get_hora_lord(ascendant):
    """
    Get the hora lord based on ascendant degree.

    The zodiac is divided into horas (half-signs), alternately
    ruled by Sun and Moon.

    Args:
        ascendant: Ascendant degree (0-360)

    Returns:
        Planet code ('SU' or 'MO')
    """
    hora = (int(ascendant / 15) % 2)
    return 'SU' if hora == 0 else 'MO'

"""
Vimshottari Dasha calculation.

Calculates the 120-year cycle of planetary periods (Mahadasha)
based on the Moon's nakshatra at birth.
"""

from datetime import timedelta
from ..data.planet_constants import DASHA_YEARS, DASHA_ORDER


def calculate_vimshottari_dasha(moon_longitude: float, birth_date) -> list:
    """
    Calculate Vimshottari Dasha periods.

    The Vimshottari Dasha system is a 120-year cycle of planetary periods
    based on the Moon's position in the natal chart.

    Args:
        moon_longitude: Moon's sidereal longitude in degrees (0-360)
        birth_date: Birth datetime object

    Returns:
        List of dasha dictionaries with 'planet', 'start', and 'end' keys
    """
    # Calculate starting dasha based on Moon's longitude
    # Each nakshatra (13.333 degrees) corresponds to one dasha lord
    start_dasha_index = int(moon_longitude * 9 / 360)

    current_date = birth_date
    dashas = []

    for i in range(9):
        planet = DASHA_ORDER[(start_dasha_index + i) % 9]
        years = DASHA_YEARS[planet]
        end_date = current_date + timedelta(days=int(years * 365.25))

        dashas.append({
            'planet': planet,
            'start': current_date,
            'end': end_date
        })

        current_date = end_date

    return dashas

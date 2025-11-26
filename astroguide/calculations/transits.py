"""
Planetary transit calculations and interpretations.

Calculates current planetary positions and their relationship
to natal chart positions.
"""

import swisseph as swe


def calculate_transits(chart, transit_date):
    """
    Calculate planetary positions for a given date.

    Args:
        chart: VedicChart object (for ayanamsa and house positions)
        transit_date: DateTime object for transit calculation

    Returns:
        Dictionary of transiting planet positions with sign and house
    """
    transits = {}
    jd = swe.julday(transit_date.year, transit_date.month, transit_date.day,
                    transit_date.hour + transit_date.minute/60.0)

    # Planet mappings for Swiss Ephemeris
    planet_mappings = {
        'SU': swe.SUN, 'MO': swe.MOON, 'MA': swe.MARS,
        'ME': swe.MERCURY, 'JU': swe.JUPITER, 'VE': swe.VENUS,
        'SA': swe.SATURN, 'RA': swe.MEAN_NODE, 'KE': swe.MEAN_NODE
    }

    for planet, swe_planet in planet_mappings.items():
        if planet == 'KE':  # Special case for Ketu
            rahu_long = swe.calc_ut(jd, swe.MEAN_NODE)[0][0]
            longitude = (rahu_long + 180) % 360  # Ketu is 180 degrees from Rahu
        else:
            longitude = swe.calc_ut(jd, swe_planet)[0][0]

        longitude = (longitude - chart.ayanamsa + 360) % 360
        transits[planet] = {
            'sign': int(longitude / 30) + 1,
            'house': next(house for house in chart.houses.values()
                         if house.contains(longitude, chart.houses[1 if house.number == 12
                                                     else house.number + 1].longitude)).number
        }

    return transits


def interpret_transits(chart, transits):
    """
    Interpret transit positions relative to natal chart.

    Args:
        chart: VedicChart object
        transits: Dictionary from calculate_transits()

    Returns:
        List of interpretation strings
    """
    interpretations = []

    for planet, transit in transits.items():
        natal_position = chart.planets[planet]

        # Angular houses are significant
        if transit['house'] in [1, 4, 7, 10]:
            interpretations.append(
                f"Transiting {planet} is in an angular house ({transit['house']}), "
                f"potentially bringing significant events related to {get_planet_significations(planet)}."
            )

        # Natal sign return
        if transit['sign'] == natal_position.sign:
            interpretations.append(
                f"Transiting {planet} is in its natal sign, potentially reactivating "
                f"themes related to its natal position."
            )

    return interpretations


def get_planet_significations(planet):
    """Get textual significations for a planet."""
    significations = {
        'SU': 'father, authority, government',
        'MO': 'mother, emotions, mind',
        'MA': 'energy, courage, siblings',
        'ME': 'communication, intelligence, business',
        'JU': 'wisdom, children, fortune',
        'VE': 'relationships, arts, luxuries',
        'SA': 'discipline, delays, karma',
        'RA': 'desires, worldly attachments',
        'KE': 'spirituality, detachment'
    }
    return significations.get(planet, 'various life areas')

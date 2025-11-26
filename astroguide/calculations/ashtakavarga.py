"""
Ashtakavarga calculation.

Ashtakavarga is a system of planetary strength measurement
that assigns points to planets based on their position
relative to other planets.
"""


def calculate_ashtakavarga(chart):
    """
    Calculate Ashtakavarga points for each planet.

    Ashtakavarga assigns benefic points to planets based on their
    positions relative to each other in the chart.

    Args:
        chart: VedicChart object

    Returns:
        Dictionary mapping planets to lists of 12 house scores
    """
    ashtakavarga = {planet: [0] * 12 for planet in ['SU', 'MO', 'MA', 'ME', 'JU', 'VE', 'SA']}

    # Benefic points definition - which houses from each planet are considered benefic
    benefic_points = {
        'SU': [1, 2, 4, 7, 8, 9, 10, 11],
        'MO': [3, 6, 7, 8, 10, 11],
        'MA': [1, 2, 4, 7, 8, 9, 10, 11],
        'ME': [1, 3, 5, 6, 7, 8, 10, 11],
        'JU': [1, 2, 3, 4, 7, 8, 10, 11],
        'VE': [1, 2, 3, 4, 5, 8, 9, 11],
        'SA': [3, 5, 6, 10, 11]
    }

    for planet in ashtakavarga:
        for house in range(12):
            for contributor in benefic_points:
                relative_position = (chart.planets[contributor].sign -
                                   chart.planets[planet].sign + house) % 12 + 1
                if relative_position in benefic_points[contributor]:
                    ashtakavarga[planet][house] += 1

    return ashtakavarga

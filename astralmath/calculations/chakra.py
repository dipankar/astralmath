"""
Sarvatobhadra Chakra calculation.

The Sarvatobhadra Chakra is a 9x9 grid used for analyzing
planetary concentrations and their effects.
"""

from math import floor


def calculate_sarvatobhadra_chakra(chart):
    """
    Calculate Sarvatobhadra Chakra - a 9x9 grid of planetary positions.

    Args:
        chart: VedicChart object

    Returns:
        9x9 list (matrix) with planetary counts in each cell
    """
    sbc = [[0 for _ in range(9)] for _ in range(9)]

    for planet in chart.planets.values():
        row = floor(planet.longitude / 40)
        col = floor((planet.longitude % 40) / (40/9))
        sbc[row][col] += 1

    return sbc

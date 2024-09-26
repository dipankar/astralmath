import flatlib
from flatlib.datetime import Datetime
from flatlib.geopos import GeoPos
from flatlib.chart import Chart
from flatlib import const

import matplotlib.pyplot as plt
import numpy as np

def create_birth_chart(date, time, lat, lon):
    date = Datetime(date, time, '+00:00')
    pos = GeoPos(lat, lon)
    return Chart(date, pos)

def plot_birth_chart(chart):
    # Set up the plot
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.axis('off')

    # Draw the outer circle (representing the zodiac)
    zodiac_circle = plt.Circle((0, 0), 1, fill=False)
    ax.add_artist(zodiac_circle)

    # Draw the inner circle (representing the houses)
    house_circle = plt.Circle((0, 0), 0.7, fill=False)
    ax.add_artist(house_circle)

    # Draw zodiac signs
    for i in range(12):
        angle = np.radians(30 * i)
        x = np.cos(angle)
        y = np.sin(angle)
        ax.text(1.1 * x, 1.1 * y, const.LIST_SIGNS[i], ha='center', va='center')

    # Draw houses
    for house in chart.houses:
        angle = np.radians(house.lon)
        x = 0.85 * np.cos(angle)
        y = 0.85 * np.sin(angle)
        ax.plot([0, x], [0, y], 'k-')
        ax.text(0.75 * x, 0.75 * y, str(house.id), ha='center', va='center')

    # Plot planets
    for obj in chart.objects:
        angle = np.radians(obj.lon)
        x = 0.6 * np.cos(angle)
        y = 0.6 * np.sin(angle)
        ax.plot(x, y, 'ro')
        ax.text(x, y, obj.id, ha='center', va='center')

    plt.title("Birth Chart (Rashi)")
    plt.tight_layout()
    plt.show()

# Example usage
date = '2000/01/01'
time = '12:00'
lat = 28.6139  # Example: New Delhi latitude
lon = 77.2090  # Example: New Delhi longitude

chart = create_birth_chart(date, time, lat, lon)
plot_birth_chart(chart)
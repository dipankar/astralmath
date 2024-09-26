import matplotlib.pyplot as plt

def draw_north_indian_chart(chart, output_path):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 4)
    ax.axis('off')

    # Draw the basic 12-house structure
    for i in range(4):
        for j in range(4):
            ax.add_patch(plt.Rectangle((i, j), 1, 1, fill=False))

    # Add house numbers and signs
    for house_num, house in chart.houses.items():
        row = (house_num - 1) // 4
        col = (house_num - 1) % 4
        ax.text(col + 0.5, 3 - row + 0.9, f"House {house_num}", ha='center', va='center', fontsize=8)
        ax.text(col + 0.5, 3 - row + 0.7, f"Sign {house.sign}", ha='center', va='center', fontsize=8)

    # Add planets to their respective houses
    for planet in chart.planets.values():
        house_num = planet.house
        row = (house_num - 1) // 4
        col = (house_num - 1) % 4
        ax.text(col + 0.5, 3 - row + 0.3, planet.name, ha='center', va='center', fontsize=8)

    plt.title("North Indian Style Chart")
    plt.savefig(output_path)
    plt.close(fig)

def draw_south_indian_chart(chart, output_path):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_xlim(0, 3)
    ax.set_ylim(0, 3)
    ax.axis('off')

    # Draw the basic 12-house structure
    for i in range(3):
        for j in range(3):
            ax.add_patch(plt.Rectangle((i, j), 1, 1, fill=False))
    
    # Add central square
    ax.add_patch(plt.Rectangle((1, 1), 1, 1, fill=False))

    # Add house numbers and signs
    house_positions = [(1,2), (2,2), (2,1), (2,0), (1,0), (0,0), (0,1), (0,2), (1,2), (1,1), (1,1), (1,1)]
    for house_num, pos in enumerate(house_positions, start=1):
        house = chart.houses[house_num]
        ax.text(pos[0] + 0.5, pos[1] + 0.8, f"Sign {house.sign}", ha='center', va='center', fontsize=8)
        
        # Add planets to their respective houses
        planets_in_house = [p.name for p in chart.planets.values() if p.house == house_num]
        planet_text = "\n".join(planets_in_house)
        ax.text(pos[0] + 0.5, pos[1] + 0.3, planet_text, ha='center', va='center', fontsize=8)

    plt.title("South Indian Style Chart")
    plt.savefig(output_path)
    plt.close(fig)

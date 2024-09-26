class Yoga:
    def __init__(self, name, description):
        self.name = name
        self.description = description

def find_yogas(chart):
    yogas = []
    
    # Example: Gaja Kesari Yoga
    if chart.planets['JU'].sign == chart.planets['MO'].sign:
        yogas.append(Yoga("Gaja Kesari", "Jupiter and Moon in the same sign, indicating power and prosperity"))
    
    # Add more yoga calculations here
    
    return yogas

def check_advanced_yogas(chart):
    yogas = []

    # Dharma-Karmadhipati Yoga
    lagna_lord = get_lord_of_sign(chart.ascendant)
    ninth_lord = get_lord_of_sign(chart.houses[9].longitude)
    tenth_lord = get_lord_of_sign(chart.houses[10].longitude)
    
    if (chart.planets[lagna_lord].house in [9, 10] or 
        chart.planets[ninth_lord].house in [1, 10] or 
        chart.planets[tenth_lord].house in [1, 9]):
        yogas.append({
            "name": "Dharma-Karmadhipati Yoga",
            "description": "This yoga indicates a strong connection between your life's purpose, career, and dharma. It suggests potential for success and recognition in your chosen field."
        })

    # Gajakesari Yoga
    if (chart.planets['JU'].sign == chart.planets['MO'].sign or 
        abs(chart.planets['JU'].sign - chart.planets['MO'].sign) == 4 or 
        abs(chart.planets['JU'].sign - chart.planets['MO'].sign) == 7):
        yogas.append({
            "name": "Gajakesari Yoga",
            "description": "This yoga forms when Jupiter and Moon are in angular houses from each other. It indicates good fortune, wisdom, and success in endeavors."
        })

    # Budha-Aditya Yoga
    if abs(chart.planets['SU'].longitude - chart.planets['ME'].longitude) <= 30:
        yogas.append({
            "name": "Budha-Aditya Yoga",
            "description": "This yoga forms when Mercury is close to the Sun. It enhances intelligence, communication skills, and can indicate success in intellectual pursuits."
        })

    # Add more advanced yogas here

    return yogas

def get_lord_of_sign(longitude):
    sign = int(longitude / 30) + 1
    lords = {
        1: 'MA', 2: 'VE', 3: 'ME', 4: 'MO', 5: 'SU', 6: 'ME',
        7: 'VE', 8: 'MA', 9: 'JU', 10: 'SA', 11: 'SA', 12: 'JU'
    }
    return lords[sign]
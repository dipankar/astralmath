from datetime import datetime, timedelta

class Dasha:
    def __init__(self, planet, start_date, end_date):
        self.planet = planet
        self.start_date = start_date
        self.end_date = end_date

def calculate_dashas(moon_longitude):
    # This is a simplified Vimshottari dasha calculation
    dasha_order = ['KE', 'VE', 'SU', 'MO', 'MA', 'RA', 'JU', 'SA', 'ME']
    dasha_years = [7, 20, 6, 10, 7, 18, 16, 19, 17]
    start_dasha = int(moon_longitude / (360/27) * 9)
    
    dashas = []
    current_date = datetime.now()
    for i in range(9):
        planet = dasha_order[(start_dasha + i) % 9]
        years = dasha_years[(start_dasha + i) % 9]
        end_date = current_date + timedelta(days=years*365.25)
        dashas.append(Dasha(planet, current_date, end_date))
        current_date = end_date
    
    return dashas
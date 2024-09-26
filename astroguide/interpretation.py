import swisseph as swe
from math import floor

def interpret_chart(chart):
    interpretation = {
        "ascendant": f"Your Ascendant (Lagna) is in sign {int(chart.ascendant / 30) + 1}, which influences your personality and approach to life.",
        "planetary_positions": {},
        "aspects": [],
        "dashas": [],
        "yogas": []
    }
    
    for planet in chart.planets.values():
        interpretation["planetary_positions"][planet.name] = f"{planet.name} is in sign {planet.sign}, house {planet.house}, and Nakshatra {planet.nakshatra.name}."
    
    for aspect in chart.aspects:
        interpretation["aspects"].append(f"{aspect.planet1.name} and {aspect.planet2.name} are in {aspect.aspect_type}.")
    
    for dasha in chart.dashas[:3]:  # Show only the first 3 dashas
        interpretation["dashas"].append(f"{dasha.planet} dasha from {dasha.start_date.date()} to {dasha.end_date.date()}")
    
    for yoga in chart.yogas:
        interpretation["yogas"].append(f"{yoga.name}: {yoga.description}")
    
    # Add some general interpretations
    sun_sign = chart.planets['SU'].sign
    moon_sign = chart.planets['MO'].sign
    
    interpretation["sun_sign"] = f"Your Sun is in sign {sun_sign}. This represents your core personality and ego."
    interpretation["moon_sign"] = f"Your Moon is in sign {moon_sign}. This represents your emotions and inner self."
    
    # Interpret Moon's Nakshatra
    moon_nakshatra = chart.planets['MO'].nakshatra
    interpretation["moon_nakshatra"] = f"Your Moon is in Nakshatra {moon_nakshatra.name}, Pada {moon_nakshatra.pada}. This influences your emotional nature and instincts."
    
    # Interpret key house placements
    for house_num in [1, 4, 7, 10]:  # Angular houses
        planets_in_house = [p.name for p in chart.planets.values() if p.house == house_num]
        if planets_in_house:
            interpretation[f"house_{house_num}"] = f"House {house_num} contains {', '.join(planets_in_house)}. This impacts {get_house_signification(house_num)}."
    
    return interpretation

def get_house_signification(house_num):
    significations = {
        1: "your self, personality, and physical body",
        2: "your wealth, family, and speech",
        3: "your siblings, courage, and communication",
        4: "your mother, home, and emotions",
        5: "your children, creativity, and romance",
        6: "your health, debts, and enemies",
        7: "your spouse, partnerships, and business",
        8: "longevity, obstacles, and hidden things",
        9: "your fortune, higher education, and spirituality",
        10: "your career, status, and authority",
        11: "your income, friendships, and aspirations",
        12: "losses, expenses, and spiritual liberation"
    }
    return significations.get(house_num, "various areas of your life")

def get_detailed_planet_interpretation(planet, chart):
    interpretations = {
        'SU': {
            'personality': ["confident", "proud", "authoritative"],
            'areas': ["father", "government", "leadership"],
            'positive': "You have a strong sense of self and natural leadership abilities.",
            'negative': "You may struggle with ego issues or being overly dominant."
        },
        'MO': {
            'personality': ["emotional", "nurturing", "changeable"],
            'areas': ["mother", "emotions", "public"],
            'positive': "You are in tune with your emotions and have a caring nature.",
            'negative': "You may be overly sensitive or have mood swings."
        },
        'MA': {
            'personality': ["energetic", "courageous", "assertive"],
            'areas': ["siblings", "courage", "property"],
            'positive': "You have drive, courage, and the energy to achieve your goals.",
            'negative': "You may be prone to aggression or impulsiveness."
        },
        'ME': {
            'personality': ["intellectual", "communicative", "adaptable"],
            'areas': ["communication", "business", "analytical skills"],
            'positive': "You have excellent communication skills and a quick, analytical mind.",
            'negative': "You may overthink things or be prone to nervousness."
        },
        'JU': {
            'personality': ["optimistic", "philosophical", "expansive"],
            'areas': ["wisdom", "wealth", "children"],
            'positive': "You have a positive outlook and the ability to see the big picture.",
            'negative': "You may be prone to excess or over-optimism."
        },
        'VE': {
            'personality': ["charming", "artistic", "harmonious"],
            'areas': ["relationships", "luxury", "creativity"],
            'positive': "You have charm, creativity, and the ability to create harmony.",
            'negative': "You may be prone to indulgence or avoiding conflict."
        },
        'SA': {
            'personality': ["disciplined", "responsible", "patient"],
            'areas': ["career", "longevity", "limitations"],
            'positive': "You have discipline, patience, and the ability to work hard towards your goals.",
            'negative': "You may be prone to pessimism or feeling restricted."
        },
        'RA': {
            'personality': ["unconventional", "innovative", "detached"],
            'areas': ["sudden changes", "foreign influences", "technological advancements"],
            'positive': "You have the ability to think outside the box and bring innovative ideas.",
            'negative': "You may struggle with feeling grounded or may be prone to deception."
        },
        'KE': {
            'personality': ["spiritual", "intuitive", "detached"],
            'areas': ["spirituality", "past life abilities", "liberation"],
            'positive': "You have strong intuition and spiritual inclinations.",
            'negative': "You may struggle with practical matters or feel disconnected from everyday life."
        }
    }

    planet_info = interpretations[planet.name]
    house = chart.houses[planet.house]
    sign = planet.sign

    interpretation = f"{planet.name} in your chart is in the {planet.house}th house and in the sign of {get_sign_name(sign)}. "
    interpretation += f"This placement influences your {', '.join(planet_info['personality'])} qualities and affects areas of life such as {', '.join(planet_info['areas'])}. "
    interpretation += f"{planet_info['positive']} However, be aware that {planet_info['negative'].lower()} "
    interpretation += f"The {planet.house}th house relates to {get_house_signification(planet.house)}, so these areas of life may be particularly influenced by {planet.name}'s energy."

    return interpretation

def get_sign_name(sign_number):
    signs = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
    return signs[sign_number - 1]

from datetime import datetime, timedelta

def calculate_vimshottari_dasha(moon_longitude, birth_date):
    dasha_years = {'KE': 7, 'VE': 20, 'SU': 6, 'MO': 10, 'MA': 7, 'RA': 18, 'JU': 16, 'SA': 19, 'ME': 17}
    dasha_order = ['KE', 'VE', 'SU', 'MO', 'MA', 'RA', 'JU', 'SA', 'ME']

    # Calculate starting dasha based on Moon's longitude
    start_dasha_index = int(moon_longitude * 9 / 360)
    
    current_date = birth_date
    dashas = []

    for i in range(9):
        planet = dasha_order[(start_dasha_index + i) % 9]
        years = dasha_years[planet]
        end_date = current_date + timedelta(days=int(years * 365.25))
        
        dashas.append({
            'planet': planet,
            'start': current_date,
            'end': end_date
        })
        
        current_date = end_date

    return dashas

def calculate_transits(chart, transit_date):
    transits = {}
    jd = swe.julday(transit_date.year, transit_date.month, transit_date.day, 
                    transit_date.hour + transit_date.minute/60.0)
    
    # Correct planet mappings for Swiss Ephemeris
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
            'house': next(house for house in chart.houses.values() if house.contains(longitude, chart.houses[1 if house.number == 12 else house.number + 1].longitude)).number
        }
    
    return transits

def interpret_transits(chart, transits):
    interpretations = []
    
    for planet, transit in transits.items():
        natal_position = chart.planets[planet]
        if transit['house'] in [1, 4, 7, 10]:  # Angular houses
            interpretations.append(f"Transiting {planet} is in an angular house ({transit['house']}), potentially bringing significant events related to {get_planet_significations(planet)}.")
        
        if transit['sign'] == natal_position.sign:
            interpretations.append(f"Transiting {planet} is in its natal sign, potentially reactivating themes related to its natal position.")
        
        # Add more transit interpretations here
    
    return interpretations

def get_planet_significations(planet):
    significations = {
        'SU': "vitality, authority, father",
        'MO': "emotions, mother, public life",
        'MA': "energy, courage, conflicts",
        'ME': "communication, intellect, business",
        'JU': "wisdom, expansion, wealth",
        'VE': "love, arts, luxuries",
        'SA': "discipline, delays, structures",
        'RA': "desires, innovations, foreigners",
        'KE': "spirituality, detachment, past karma"
    }
    return significations.get(planet, "various areas of life")

def calculate_ashtakavarga(chart):
    ashtakavarga = {planet: [0] * 12 for planet in ['SU', 'MO', 'MA', 'ME', 'JU', 'VE', 'SA']}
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
                if (chart.planets[contributor].sign - chart.planets[planet].sign + house) % 12 + 1 in benefic_points[contributor]:
                    ashtakavarga[planet][house] += 1
    
    return ashtakavarga

def calculate_sarvatobhadra_chakra(chart):
    sbc = [[0 for _ in range(9)] for _ in range(9)]
    
    for planet in chart.planets.values():
        row = floor(planet.longitude / 40)
        col = floor((planet.longitude % 40) / (40/9))
        sbc[row][col] += 1
    
    return sbc

def interpret_ashtakavarga(ashtakavarga):
    interpretation = {}
    for planet, points in ashtakavarga.items():
        total_points = sum(points)
        strong_houses = [i+1 for i, p in enumerate(points) if p > 4]
        interpretation[planet] = f"{planet} has a total of {total_points} bindus. It is strong in houses {', '.join(map(str, strong_houses))}."
    return interpretation

def interpret_sarvatobhadra_chakra(sbc):
    interpretation = "The Sarvatobhadra Chakra shows concentration of planetary energies in the following areas:\n"
    for i, row in enumerate(sbc):
        for j, cell in enumerate(row):
            if cell > 0:
                interpretation += f"Row {i+1}, Column {j+1}: {cell} planet(s)\n"
    return interpretation

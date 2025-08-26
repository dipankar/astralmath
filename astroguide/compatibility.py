from .utils import get_sign_name


def calculate_compatibility(chart1, chart2):
    compatibility = {
        "overall_score": 0,
        "aspects": {
            "moon_sign_compatibility": 0,
            "ascendant_compatibility": 0,
            "venus_compatibility": 0,
            "mars_compatibility": 0,
            "nakshatra_compatibility": 0,
            "kuta_score": 0
        },
        "detailed_analysis": {}
    }

    # Moon sign compatibility
    moon_sign_distance = abs(chart1.planets['MO'].sign - chart2.planets['MO'].sign)
    compatibility["aspects"]["moon_sign_compatibility"] = (7 - min(moon_sign_distance, 12 - moon_sign_distance)) / 7 * 36

    # Ascendant compatibility
    ascendant_distance = abs(int(chart1.ascendant / 30) - int(chart2.ascendant / 30))
    compatibility["aspects"]["ascendant_compatibility"] = (7 - min(ascendant_distance, 12 - ascendant_distance)) / 7 * 7

    # Venus compatibility
    venus_distance = abs(chart1.planets['VE'].sign - chart2.planets['VE'].sign)
    compatibility["aspects"]["venus_compatibility"] = (7 - min(venus_distance, 12 - venus_distance)) / 7 * 20

    # Mars compatibility
    mars_distance = abs(chart1.planets['MA'].sign - chart2.planets['MA'].sign)
    compatibility["aspects"]["mars_compatibility"] = (7 - min(mars_distance, 12 - mars_distance)) / 7 * 37

    # Calculate overall score
    compatibility["overall_score"] = sum(compatibility["aspects"].values())

    # Generate description
    if compatibility["overall_score"] >= 70:
        compatibility["description"] = "This is a highly compatible match with strong potential for a harmonious relationship."
    elif compatibility["overall_score"] >= 50:
        compatibility["description"] = "This match shows good compatibility. There may be some challenges, but overall it's a positive pairing."
    else:
        compatibility["description"] = "This match may face significant challenges. Careful consideration and effort will be needed to overcome differences."

    # Nakshatra compatibility
    nakshatra_distance = abs(chart1.planets['MO'].nakshatra.index - chart2.planets['MO'].nakshatra.index)
    compatibility["aspects"]["nakshatra_compatibility"] = (13 - min(nakshatra_distance, 27 - nakshatra_distance)) / 13 * 10

    # Kuta analysis (simplified version of the 10 Kuta system)
    kuta_score = calculate_kuta_score(chart1, chart2)
    compatibility["aspects"]["kuta_score"] = kuta_score

    # Calculate overall score
    compatibility["overall_score"] = sum(compatibility["aspects"].values())

    # Detailed analysis
    compatibility["detailed_analysis"] = interpret_compatibility(compatibility)

    return compatibility

def calculate_kuta_score(chart1, chart2):
    # Simplified Kuta calculation (normally includes 10 factors)
    varna_kuta = calculate_varna_kuta(chart1, chart2)
    vasya_kuta = calculate_vasya_kuta(chart1, chart2)
    tara_kuta = calculate_tara_kuta(chart1, chart2)
    yoni_kuta = calculate_yoni_kuta(chart1, chart2)

    return (varna_kuta + vasya_kuta + tara_kuta + yoni_kuta) / 4 * 36  # Scaling to match other scores

def calculate_varna_kuta(chart1, chart2):
    # Simplified Varna Kuta calculation
    varna_order = {'Brahmin': 3, 'Kshatriya': 2, 'Vaishya': 1, 'Shudra': 0}
    moon1_varna = varna_order[get_varna(chart1.planets['MO'].sign)]
    moon2_varna = varna_order[get_varna(chart2.planets['MO'].sign)]
    return 1 if moon1_varna >= moon2_varna else 0

def calculate_vasya_kuta(chart1, chart2):
    # Simplified Vasya Kuta calculation
    vasya_groups = [
        ['LEO', 'ARI'], ['CAN', 'SCO'], ['GEM', 'LIB'], ['TAU', 'CAP'],
        ['VIR', 'AQU', 'PIS']
    ]
    moon1_sign = get_sign_name(chart1.planets['MO'].sign)
    moon2_sign = get_sign_name(chart2.planets['MO'].sign)
    return any(moon1_sign in group and moon2_sign in group for group in vasya_groups)

def calculate_tara_kuta(chart1, chart2):
    # Simplified Tara Kuta calculation
    nakshatra1 = chart1.planets['MO'].nakshatra.index + 1
    nakshatra2 = chart2.planets['MO'].nakshatra.index + 1
    tara = (nakshatra2 - nakshatra1 + 27) % 9
    good_taras = [1, 3, 5, 7]
    return 1 if tara in good_taras else 0

def calculate_yoni_kuta(chart1, chart2):
    # Simplified Yoni Kuta calculation
    yoni_animals = [
        'Horse', 'Elephant', 'Sheep', 'Snake', 'Dog', 'Cat', 'Rat', 'Cow',
        'Buffalo', 'Tiger', 'Hare', 'Monkey', 'Mongoose', 'Lion', 'Horse'
    ]
    yoni1 = yoni_animals[chart1.planets['MO'].nakshatra.index % 14]
    yoni2 = yoni_animals[chart2.planets['MO'].nakshatra.index % 14]
    return 1 if yoni1 == yoni2 else 0

def get_varna(sign):
    varnas = {
        1: 'Kshatriya', 2: 'Vaishya', 3: 'Vaishya', 4: 'Brahmin',
        5: 'Kshatriya', 6: 'Vaishya', 7: 'Vaishya', 8: 'Kshatriya',
        9: 'Brahmin', 10: 'Vaishya', 11: 'Shudra', 12: 'Brahmin'
    }
    return varnas[sign]

def interpret_compatibility(compatibility):
    interpretation = {}
    
    for aspect, score in compatibility["aspects"].items():
        if aspect == "moon_sign_compatibility":
            interpretation[aspect] = interpret_moon_compatibility(score)
        elif aspect == "ascendant_compatibility":
            interpretation[aspect] = interpret_ascendant_compatibility(score)
        elif aspect == "venus_compatibility":
            interpretation[aspect] = interpret_venus_compatibility(score)
        elif aspect == "mars_compatibility":
            interpretation[aspect] = interpret_mars_compatibility(score)
        elif aspect == "nakshatra_compatibility":
            interpretation[aspect] = interpret_nakshatra_compatibility(score)
        elif aspect == "kuta_score":
            interpretation[aspect] = interpret_kuta_score(score)

    overall_score = compatibility["overall_score"]
    if overall_score >= 70:
        interpretation["overall"] = "This is a highly compatible match with strong potential for a harmonious relationship."
    elif overall_score >= 50:
        interpretation["overall"] = "This match shows good compatibility. There may be some challenges, but overall it's a positive pairing."
    else:
        interpretation["overall"] = "This match may face significant challenges. Careful consideration and effort will be needed to overcome differences."

    return interpretation

def interpret_moon_compatibility(score):
    if score > 30:
        return "The Moon signs are very compatible, indicating strong emotional harmony and understanding between the partners."
    elif score > 20:
        return "There is good emotional compatibility, but some differences in emotional needs and expressions may require attention."
    else:
        return "There may be significant differences in emotional needs and expression. Open communication will be crucial for emotional harmony."

def interpret_ascendant_compatibility(score):
    if score > 5:
        return "The Ascendants are highly compatible, suggesting a natural affinity and similar approaches to life."
    elif score > 3:
        return "The Ascendants show moderate compatibility. There's potential for understanding, but some differences in personality may arise."
    else:
        return "The Ascendants have low compatibility. The partners may have different perspectives and approaches to life, requiring mutual understanding and adaptation."

def interpret_venus_compatibility(score):
    if score > 15:
        return "Venus positions are highly compatible, indicating strong potential for love, affection, and shared enjoyment in the relationship."
    elif score > 10:
        return "Venus positions show good compatibility. There's potential for harmony in love and shared interests, with some areas for growth."
    else:
        return "Venus positions have low compatibility. The partners may have different ideas about love, affection, and pleasure, requiring compromise and understanding."

def interpret_mars_compatibility(score):
    if score > 30:
        return "Mars positions are highly compatible, suggesting strong sexual attraction and aligned energy levels. The couple may work well together on shared goals."
    elif score > 20:
        return "Mars positions show good compatibility. There's potential for physical attraction and shared drive, but some differences in approach may occur."
    else:
        return "Mars positions have low compatibility. The couple may experience differences in energy levels, assertiveness, or approaches to achieving goals."

def interpret_nakshatra_compatibility(score):
    if score > 7:
        return "The Nakshatras are highly compatible, indicating a deep spiritual and karmic connection between the partners."
    elif score > 5:
        return "The Nakshatras show good compatibility. There's a positive karmic link, but some areas may require conscious effort to harmonize."
    else:
        return "The Nakshatras have low compatibility. The karmic connection may involve challenges that offer opportunities for growth and learning."

def interpret_kuta_score(score):
    if score > 25:
        return "The Kuta analysis shows high compatibility across various traditional factors, suggesting a well-matched partnership according to Vedic principles."
    elif score > 15:
        return "The Kuta score indicates moderate compatibility. While there are strong points of connection, some traditional factors may require attention."
    else:
        return "The Kuta score suggests challenges in traditional compatibility factors. Careful consideration of these elements may be beneficial for the relationship."

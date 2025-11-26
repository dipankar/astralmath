from .utils import get_sign_name
from .data.planet_constants import VARNA_MAP, VARNA_ORDER, VASYA_GROUPS, get_yoni_for_nakshatra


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
        "detailed_analysis": {},
        "ashtakoota": {}  # 8-fold Guna Milan scores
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

    # Nakshatra compatibility
    nakshatra_distance = abs(chart1.planets['MO'].nakshatra.index - chart2.planets['MO'].nakshatra.index)
    compatibility["aspects"]["nakshatra_compatibility"] = (13 - min(nakshatra_distance, 27 - nakshatra_distance)) / 13 * 10

    # Calculate Ashtakoota (8 Kutas) with proper scores and max values
    ashtakoota = calculate_ashtakoota(chart1, chart2)
    compatibility["ashtakoota"] = ashtakoota
    compatibility["aspects"]["kuta_score"] = ashtakoota["total"]["score"]

    # Calculate overall score (use Ashtakoota total as primary)
    compatibility["overall_score"] = ashtakoota["total"]["score"]

    # Generate description based on Ashtakoota score
    score = compatibility["overall_score"]
    if score >= 27:
        compatibility["description"] = "Excellent match! This is a highly compatible pairing with strong potential for a harmonious and fulfilling relationship."
    elif score >= 18:
        compatibility["description"] = "Good compatibility. This match shows positive potential with some areas that may need attention and understanding."
    elif score >= 12:
        compatibility["description"] = "Average compatibility. This relationship will require effort and compromise from both partners to thrive."
    else:
        compatibility["description"] = "Challenging match. Significant differences exist that will require considerable effort to overcome."

    # Detailed analysis
    compatibility["detailed_analysis"] = interpret_compatibility(compatibility)

    return compatibility


def calculate_ashtakoota(chart1, chart2):
    """
    Calculate Ashtakoota (8-fold) Guna Milan scores.

    Returns dict with each koota's score and max_score.
    """
    ashtakoota = {}

    # 1. Varna Koota (1 point max) - Spiritual/ego compatibility
    varna_score = calculate_varna_kuta(chart1, chart2)
    ashtakoota["varna"] = {"score": varna_score, "max_score": 1}

    # 2. Vashya Koota (2 points max) - Dominance/control
    vashya_score = calculate_vasya_kuta(chart1, chart2) * 2
    ashtakoota["vashya"] = {"score": vashya_score, "max_score": 2}

    # 3. Tara Koota (3 points max) - Birth star compatibility
    tara_score = calculate_tara_kuta(chart1, chart2) * 3
    ashtakoota["tara"] = {"score": tara_score, "max_score": 3}

    # 4. Yoni Koota (4 points max) - Sexual/physical compatibility
    yoni_score = calculate_yoni_kuta(chart1, chart2) * 4
    ashtakoota["yoni"] = {"score": yoni_score, "max_score": 4}

    # 5. Graha Maitri (5 points max) - Planetary friendship
    graha_score = calculate_graha_maitri(chart1, chart2)
    ashtakoota["graha_maitri"] = {"score": graha_score, "max_score": 5}

    # 6. Gana Koota (6 points max) - Temperament
    gana_score = calculate_gana_kuta(chart1, chart2)
    ashtakoota["gana"] = {"score": gana_score, "max_score": 6}

    # 7. Bhakoot Koota (7 points max) - Love/emotional compatibility
    bhakoot_score = calculate_bhakoot_kuta(chart1, chart2)
    ashtakoota["bhakoot"] = {"score": bhakoot_score, "max_score": 7}

    # 8. Nadi Koota (8 points max) - Health/progeny
    nadi_score = calculate_nadi_kuta(chart1, chart2)
    ashtakoota["nadi"] = {"score": nadi_score, "max_score": 8}

    # Total
    total_score = sum(k["score"] for k in ashtakoota.values())
    ashtakoota["total"] = {"score": total_score, "max_score": 36}

    return ashtakoota

def calculate_kuta_score(chart1, chart2):
    # Simplified Kuta calculation (normally includes 10 factors)
    varna_kuta = calculate_varna_kuta(chart1, chart2)
    vasya_kuta = calculate_vasya_kuta(chart1, chart2)
    tara_kuta = calculate_tara_kuta(chart1, chart2)
    yoni_kuta = calculate_yoni_kuta(chart1, chart2)

    return (varna_kuta + vasya_kuta + tara_kuta + yoni_kuta) / 4 * 36  # Scaling to match other scores

def calculate_varna_kuta(chart1, chart2):
    # Simplified Varna Kuta calculation
    moon1_varna = VARNA_ORDER[VARNA_MAP[chart1.planets['MO'].sign]]
    moon2_varna = VARNA_ORDER[VARNA_MAP[chart2.planets['MO'].sign]]
    return 1 if moon1_varna >= moon2_varna else 0

def calculate_vasya_kuta(chart1, chart2):
    # Simplified Vasya Kuta calculation
    moon1_sign = get_sign_name(chart1.planets['MO'].sign)
    moon2_sign = get_sign_name(chart2.planets['MO'].sign)

    # Normalize to 3-letter codes for comparison
    sign1_code = moon1_sign[:3].upper()
    sign2_code = moon2_sign[:3].upper()

    # Check if both signs are in same vasya group
    for group in VASYA_GROUPS:
        group_codes = [s[:3].upper() for s in group]
        if sign1_code in group_codes and sign2_code in group_codes:
            return 1
    return 0

def calculate_tara_kuta(chart1, chart2):
    # Simplified Tara Kuta calculation
    nakshatra1 = chart1.planets['MO'].nakshatra.index + 1
    nakshatra2 = chart2.planets['MO'].nakshatra.index + 1
    tara = (nakshatra2 - nakshatra1 + 27) % 9
    good_taras = [1, 3, 5, 7]
    return 1 if tara in good_taras else 0

def calculate_yoni_kuta(chart1, chart2):
    # Simplified Yoni Kuta calculation
    yoni1 = get_yoni_for_nakshatra(chart1.planets['MO'].nakshatra.index)
    yoni2 = get_yoni_for_nakshatra(chart2.planets['MO'].nakshatra.index)
    return 1 if yoni1 == yoni2 else 0


def calculate_graha_maitri(chart1, chart2):
    """
    Calculate Graha Maitri (planetary friendship) - 5 points max.
    Based on the lords of the Moon signs.
    """
    # Sign lords
    sign_lords = {
        1: 'MA', 2: 'VE', 3: 'ME', 4: 'MO', 5: 'SU', 6: 'ME',
        7: 'VE', 8: 'MA', 9: 'JU', 10: 'SA', 11: 'SA', 12: 'JU'
    }

    # Planetary friendships (simplified)
    friendships = {
        'SU': ['MO', 'MA', 'JU'],
        'MO': ['SU', 'ME'],
        'MA': ['SU', 'MO', 'JU'],
        'ME': ['SU', 'VE'],
        'JU': ['SU', 'MO', 'MA'],
        'VE': ['ME', 'SA'],
        'SA': ['ME', 'VE']
    }

    lord1 = sign_lords.get(chart1.planets['MO'].sign, 'SU')
    lord2 = sign_lords.get(chart2.planets['MO'].sign, 'SU')

    # Same lord = 5 points
    if lord1 == lord2:
        return 5

    # Mutual friends = 4 points
    if lord2 in friendships.get(lord1, []) and lord1 in friendships.get(lord2, []):
        return 4

    # One-sided friendship = 2 points
    if lord2 in friendships.get(lord1, []) or lord1 in friendships.get(lord2, []):
        return 2

    # Neutral/enemies = 0 points
    return 0


def calculate_gana_kuta(chart1, chart2):
    """
    Calculate Gana Koota (temperament) - 6 points max.
    Based on the nakshatra's Gana (Deva, Manushya, Rakshasa).
    """
    # Nakshatra Gana mapping (0-26 nakshatra index)
    nakshatra_gana = {
        # Deva (divine) nakshatras
        0: 'Deva', 4: 'Deva', 6: 'Deva', 7: 'Deva', 8: 'Deva',
        12: 'Deva', 13: 'Deva', 16: 'Deva', 21: 'Deva', 26: 'Deva',
        # Manushya (human) nakshatras
        1: 'Manushya', 3: 'Manushya', 5: 'Manushya', 10: 'Manushya',
        11: 'Manushya', 14: 'Manushya', 19: 'Manushya', 20: 'Manushya',
        # Rakshasa (demon) nakshatras
        2: 'Rakshasa', 9: 'Rakshasa', 15: 'Rakshasa', 17: 'Rakshasa',
        18: 'Rakshasa', 22: 'Rakshasa', 23: 'Rakshasa', 24: 'Rakshasa', 25: 'Rakshasa'
    }

    gana1 = nakshatra_gana.get(chart1.planets['MO'].nakshatra.index, 'Manushya')
    gana2 = nakshatra_gana.get(chart2.planets['MO'].nakshatra.index, 'Manushya')

    # Same Gana = 6 points
    if gana1 == gana2:
        return 6

    # Deva-Manushya = 3 points
    if (gana1 == 'Deva' and gana2 == 'Manushya') or (gana1 == 'Manushya' and gana2 == 'Deva'):
        return 3

    # Manushya-Rakshasa = 1 point
    if (gana1 == 'Manushya' and gana2 == 'Rakshasa') or (gana1 == 'Rakshasa' and gana2 == 'Manushya'):
        return 1

    # Deva-Rakshasa = 0 points
    return 0


def calculate_bhakoot_kuta(chart1, chart2):
    """
    Calculate Bhakoot Koota (love/emotional) - 7 points max.
    Based on the distance between Moon signs.
    """
    moon1_sign = chart1.planets['MO'].sign
    moon2_sign = chart2.planets['MO'].sign

    # Calculate distance (1-indexed signs)
    distance = ((moon2_sign - moon1_sign) % 12) + 1

    # Favorable combinations (2/12, 3/11, 4/10, 5/9, 6/8 relationships)
    favorable = [2, 3, 4, 5, 6, 8, 9, 10, 11, 12]

    # Inauspicious combinations (6/8 and 2/12 can be negative in some interpretations)
    # but simplified version gives points for non-same signs
    if distance == 1 or distance == 7:  # Same sign or 7th from
        return 7
    elif distance in [5, 9]:  # Trine relationship
        return 7
    elif distance in [2, 12]:
        return 0  # 2/12 Bhakoot dosha
    elif distance in [6, 8]:
        return 0  # 6/8 Bhakoot dosha
    else:
        return 4  # Moderate compatibility


def calculate_nadi_kuta(chart1, chart2):
    """
    Calculate Nadi Koota (health/progeny) - 8 points max.
    Based on the nakshatra's Nadi (Aadi, Madhya, Antya).
    """
    # Nakshatra Nadi mapping
    nakshatra_nadi = {
        # Aadi (beginning) nakshatras
        0: 'Aadi', 3: 'Aadi', 6: 'Aadi', 9: 'Aadi', 12: 'Aadi',
        15: 'Aadi', 18: 'Aadi', 21: 'Aadi', 24: 'Aadi',
        # Madhya (middle) nakshatras
        1: 'Madhya', 4: 'Madhya', 7: 'Madhya', 10: 'Madhya', 13: 'Madhya',
        16: 'Madhya', 19: 'Madhya', 22: 'Madhya', 25: 'Madhya',
        # Antya (end) nakshatras
        2: 'Antya', 5: 'Antya', 8: 'Antya', 11: 'Antya', 14: 'Antya',
        17: 'Antya', 20: 'Antya', 23: 'Antya', 26: 'Antya'
    }

    nadi1 = nakshatra_nadi.get(chart1.planets['MO'].nakshatra.index, 'Madhya')
    nadi2 = nakshatra_nadi.get(chart2.planets['MO'].nakshatra.index, 'Madhya')

    # Different Nadi = 8 points (no Nadi dosha)
    if nadi1 != nadi2:
        return 8

    # Same Nadi = 0 points (Nadi dosha - considered inauspicious)
    return 0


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

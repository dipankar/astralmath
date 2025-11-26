"""
Chart interpretation functions.

Converts chart data into human-readable textual interpretations.
"""

from ..utils import get_house_signification, get_sign_name


def interpret_chart(chart):
    """
    Generate comprehensive chart interpretation.

    Args:
        chart: VedicChart object

    Returns:
        Dictionary with interpretation strings for various chart components
    """
    interpretation = {
        "ascendant": f"Your Ascendant (Lagna) is in sign {int(chart.ascendant / 30) + 1}, which influences your personality and approach to life.",
        "planetary_positions": {},
        "aspects": [],
        "dashas": [],
        "yogas": []
    }

    for planet in chart.planets.values():
        interpretation["planetary_positions"][planet.name] = (
            f"{planet.name} is in sign {planet.sign}, house {planet.house}, "
            f"and Nakshatra {planet.nakshatra.name}."
        )

    for aspect in chart.aspects:
        interpretation["aspects"].append(
            f"{aspect.planet1.name} and {aspect.planet2.name} are in {aspect.aspect_type}."
        )

    for dasha in chart.vimshottari_dasha[:3]:  # Show only the first 3 dashas
        interpretation["dashas"].append(
            f"{dasha['planet']} dasha from {dasha['start'].date()} to {dasha['end'].date()}"
        )

    for yoga in chart.yogas:
        interpretation["yogas"].append(f"{yoga.name}: {yoga.description}")

    # General interpretations
    sun_sign = chart.planets['SU'].sign
    moon_sign = chart.planets['MO'].sign

    interpretation["sun_sign"] = (
        f"Your Sun is in sign {sun_sign}. This represents your core personality and ego."
    )
    interpretation["moon_sign"] = (
        f"Your Moon is in sign {moon_sign}. This represents your emotions and inner self."
    )

    # Moon's Nakshatra
    moon_nakshatra = chart.planets['MO'].nakshatra
    interpretation["moon_nakshatra"] = (
        f"Your Moon is in Nakshatra {moon_nakshatra.name}, Pada {moon_nakshatra.pada}. "
        f"This influences your emotional nature and instincts."
    )

    # House placements
    interpretation.update(interpret_house_placements(chart))

    return interpretation


def interpret_house_placements(chart):
    """
    Interpret planets in angular houses (1, 4, 7, 10).

    Args:
        chart: VedicChart object

    Returns:
        Dictionary with house interpretation strings
    """
    interpretations = {}
    for house_num in [1, 4, 7, 10]:  # Angular houses
        planets_in_house = [p.name for p in chart.planets.values() if p.house == house_num]
        if planets_in_house:
            interpretations[f"house_{house_num}"] = (
                f"House {house_num} contains {', '.join(planets_in_house)}. "
                f"This impacts {get_house_signification(house_num)}."
            )
    return interpretations


def get_detailed_planet_interpretation(planet, chart):
    """
    Get detailed interpretation for a specific planet in the chart.

    Args:
        planet: Planet object
        chart: VedicChart object

    Returns:
        Detailed interpretation string
    """
    # Planet interpretation data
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
    sign = planet.sign

    interpretation = (
        f"{planet.name} in your chart is in the {planet.house}th house and in the sign of {get_sign_name(sign)}. "
        f"This placement influences your {', '.join(planet_info['personality'])} qualities and "
        f"affects areas of life such as {', '.join(planet_info['areas'])}. "
        f"{planet_info['positive']} However, be aware that {planet_info['negative'].lower()} "
        f"The {planet.house}th house relates to {get_house_signification(planet.house)}, "
        f"so these areas of life may be particularly influenced by {planet.name}'s energy."
    )

    return interpretation

"""
Chart Context Formatter for the Astrology Agent.

Formats VedicChart data into optimal representations for LLM consumption,
including full context, category-specific context, and summaries.
"""

from typing import Dict, Any, List, Optional

# Zodiac sign names
SIGN_NAMES = [
    "Aries", "Taurus", "Gemini", "Cancer",
    "Leo", "Virgo", "Libra", "Scorpio",
    "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]

# Planet full names
PLANET_NAMES = {
    "SU": "Sun",
    "MO": "Moon",
    "MA": "Mars",
    "ME": "Mercury",
    "JU": "Jupiter",
    "VE": "Venus",
    "SA": "Saturn",
    "RA": "Rahu",
    "KE": "Ketu",
}

# House significations for context
HOUSE_MEANINGS = {
    1: "Self, personality, physical body, vitality",
    2: "Wealth, family, speech, food, early education",
    3: "Siblings, courage, short travels, communication",
    4: "Mother, home, property, vehicles, education",
    5: "Children, intelligence, creativity, romance, past merit",
    6: "Enemies, diseases, debts, service, obstacles",
    7: "Marriage, partnerships, business, public dealings",
    8: "Longevity, transformation, inheritance, occult",
    9: "Fortune, father, religion, higher learning, long travel",
    10: "Career, status, authority, public image, karma",
    11: "Gains, income, elder siblings, aspirations, friends",
    12: "Losses, expenses, foreign lands, spirituality, liberation",
}


class ChartContextFormatter:
    """
    Formats chart data for optimal LLM consumption.

    Provides various formatting methods depending on the use case:
    - Full context for detailed analysis
    - Category-specific context for focused questions
    - Brief summaries for classification
    """

    @classmethod
    def create_summary(cls, chart) -> Dict[str, Any]:
        """
        Create a brief summary from a VedicChart object.

        Args:
            chart: VedicChart instance

        Returns:
            Dictionary with key chart information
        """
        planets = chart.planets

        # Get Moon data
        moon = planets.get('MO')
        moon_sign = SIGN_NAMES[moon.sign - 1] if moon and moon.sign else "Unknown"
        moon_nakshatra = moon.nakshatra.name if moon and moon.nakshatra else "Unknown"

        # Get Sun data
        sun = planets.get('SU')
        sun_sign = SIGN_NAMES[sun.sign - 1] if sun and sun.sign else "Unknown"

        # Get Ascendant
        asc_sign_num = int(chart.ascendant / 30) + 1
        asc_sign = SIGN_NAMES[asc_sign_num - 1] if 1 <= asc_sign_num <= 12 else "Unknown"

        # Get current dasha
        current_dasha = "Unknown"
        if chart.vimshottari_dasha:
            first_dasha = chart.vimshottari_dasha[0]
            if isinstance(first_dasha, dict):
                current_dasha = first_dasha.get('planet', 'Unknown')

        # Count yogas
        yoga_count = len(chart.advanced_yogas) if chart.advanced_yogas else 0

        return {
            "ascendant": asc_sign,
            "ascendant_degree": round(chart.ascendant, 2),
            "sun_sign": sun_sign,
            "moon_sign": moon_sign,
            "moon_nakshatra": moon_nakshatra,
            "current_dasha": current_dasha,
            "yoga_count": yoga_count,
        }

    @classmethod
    def format_full_context(cls, chart) -> str:
        """
        Format complete chart data for comprehensive analysis.

        Args:
            chart: VedicChart instance

        Returns:
            Formatted string with full chart details
        """
        lines = []

        # Header
        lines.append("=" * 50)
        lines.append("VEDIC BIRTH CHART ANALYSIS DATA")
        lines.append("=" * 50)

        # Ascendant
        asc_sign_num = int(chart.ascendant / 30) + 1
        asc_sign = SIGN_NAMES[asc_sign_num - 1] if 1 <= asc_sign_num <= 12 else "Unknown"
        asc_degree = chart.ascendant % 30
        lines.append(f"\nASCENDANT (Lagna): {asc_sign} at {asc_degree:.2f} degrees")

        # Planetary Positions
        lines.append("\n" + "-" * 30)
        lines.append("PLANETARY POSITIONS")
        lines.append("-" * 30)

        for code, planet in chart.planets.items():
            name = PLANET_NAMES.get(code, code)
            sign = SIGN_NAMES[planet.sign - 1] if planet.sign else "Unknown"
            house = planet.house
            nakshatra = planet.nakshatra.name if planet.nakshatra else "Unknown"
            longitude = planet.longitude % 30

            lines.append(
                f"{name}: {sign} ({longitude:.2f}°) in House {house}, "
                f"Nakshatra: {nakshatra}"
            )

        # House Cusps and Occupants
        lines.append("\n" + "-" * 30)
        lines.append("HOUSES (Bhavas)")
        lines.append("-" * 30)

        for num, house in sorted(chart.houses.items()):
            sign = SIGN_NAMES[house.sign - 1] if house.sign else "Unknown"
            planets_in = [PLANET_NAMES.get(p.name, p.name) for p in house.planets] if house.planets else []
            meaning = HOUSE_MEANINGS.get(num, "")

            planets_str = f" - Planets: {', '.join(planets_in)}" if planets_in else " - Empty"
            lines.append(f"House {num} ({sign}){planets_str}")
            lines.append(f"   Signifies: {meaning}")

        # Dasha Periods
        lines.append("\n" + "-" * 30)
        lines.append("VIMSHOTTARI DASHA PERIODS")
        lines.append("-" * 30)

        for i, dasha in enumerate(chart.vimshottari_dasha[:7]):
            if isinstance(dasha, dict):
                planet = dasha.get('planet', 'Unknown')
                start = dasha.get('start', '')
                end = dasha.get('end', '')
                prefix = "→ CURRENT: " if i == 0 else f"  {i+1}. "
                lines.append(f"{prefix}{planet} Dasha: {start} to {end}")

        # Yogas
        if chart.advanced_yogas:
            lines.append("\n" + "-" * 30)
            lines.append("YOGA FORMATIONS")
            lines.append("-" * 30)

            for yoga in chart.advanced_yogas[:10]:
                if isinstance(yoga, dict):
                    name = yoga.get('name', 'Unknown')
                    desc = yoga.get('description', '')
                    lines.append(f"• {name}: {desc}")

        # Aspects
        if chart.aspects:
            lines.append("\n" + "-" * 30)
            lines.append("PLANETARY ASPECTS")
            lines.append("-" * 30)

            for aspect in chart.aspects[:15]:
                p1 = PLANET_NAMES.get(aspect.planet1.name, aspect.planet1.name)
                p2 = PLANET_NAMES.get(aspect.planet2.name, aspect.planet2.name)
                lines.append(f"• {p1} {aspect.aspect_type} {p2}")

        return "\n".join(lines)

    @classmethod
    def format_for_category(cls, chart, category: str) -> str:
        """
        Format chart data focused on a specific question category.

        Args:
            chart: VedicChart instance
            category: Question category (career, relationships, health, etc.)

        Returns:
            Category-focused formatted string
        """
        # Define relevant houses and planets for each category
        category_config = {
            "career": {
                "houses": [1, 2, 6, 10, 11],
                "planets": ["SU", "SA", "ME", "JU"],
                "title": "CAREER & PROFESSION ANALYSIS"
            },
            "relationships": {
                "houses": [1, 5, 7, 8, 12],
                "planets": ["VE", "MO", "JU", "MA"],
                "title": "RELATIONSHIPS & MARRIAGE ANALYSIS"
            },
            "health": {
                "houses": [1, 6, 8, 12],
                "planets": ["SU", "MO", "MA", "SA"],
                "title": "HEALTH & WELLBEING ANALYSIS"
            },
            "timing": {
                "houses": [1, 5, 9, 10, 11],
                "planets": ["JU", "SA", "SU", "MO"],
                "title": "TIMING & DASHA ANALYSIS"
            },
            "spiritual": {
                "houses": [1, 5, 9, 12],
                "planets": ["JU", "KE", "MO", "SU"],
                "title": "SPIRITUAL PATH ANALYSIS"
            },
        }

        config = category_config.get(category, {
            "houses": list(range(1, 13)),
            "planets": list(PLANET_NAMES.keys()),
            "title": "GENERAL CHART ANALYSIS"
        })

        lines = []
        lines.append("=" * 40)
        lines.append(config["title"])
        lines.append("=" * 40)

        # Key houses for this category
        lines.append("\nKEY HOUSES:")
        for house_num in config["houses"]:
            house = chart.houses.get(house_num)
            if house:
                sign = SIGN_NAMES[house.sign - 1] if house.sign else "Unknown"
                planets_in = [PLANET_NAMES.get(p.name, p.name) for p in house.planets] if house.planets else []
                meaning = HOUSE_MEANINGS.get(house_num, "")

                planets_str = f"Occupied by: {', '.join(planets_in)}" if planets_in else "Empty"
                lines.append(f"\nHouse {house_num} ({sign}) - {meaning}")
                lines.append(f"  {planets_str}")

        # Key planets for this category
        lines.append("\nKEY PLANETS:")
        for code in config["planets"]:
            planet = chart.planets.get(code)
            if planet:
                name = PLANET_NAMES.get(code, code)
                sign = SIGN_NAMES[planet.sign - 1] if planet.sign else "Unknown"
                lines.append(
                    f"\n{name}: {sign} in House {planet.house}"
                    f" (Nakshatra: {planet.nakshatra.name if planet.nakshatra else 'Unknown'})"
                )

        # Current dasha context
        lines.append("\nCURRENT TIMING:")
        for dasha in chart.vimshottari_dasha[:3]:
            if isinstance(dasha, dict):
                planet = dasha.get('planet', 'Unknown')
                start = dasha.get('start', '')
                end = dasha.get('end', '')
                lines.append(f"  {planet} Dasha: {start} to {end}")

        # Relevant yogas
        if chart.advanced_yogas:
            lines.append("\nRELEVANT YOGAS:")
            for yoga in chart.advanced_yogas[:5]:
                if isinstance(yoga, dict):
                    lines.append(f"  • {yoga.get('name', 'Unknown')}: {yoga.get('description', '')}")

        return "\n".join(lines)

    @classmethod
    def create_brief_summary(cls, chart) -> str:
        """
        Create a one-line summary for quick classification.

        Args:
            chart: VedicChart instance

        Returns:
            Brief summary string
        """
        summary = cls.create_summary(chart)

        return (
            f"Ascendant: {summary['ascendant']}, "
            f"Sun: {summary['sun_sign']}, "
            f"Moon: {summary['moon_sign']} ({summary['moon_nakshatra']}), "
            f"Current Dasha: {summary['current_dasha']}, "
            f"{summary['yoga_count']} active yogas"
        )

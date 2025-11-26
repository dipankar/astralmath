"""
Response formatters for API responses.

Converts domain objects (charts, planets, etc.) into API response formats.
"""


class ChartResponseFormatter:
    """Formatter for chart data to API responses."""

    @staticmethod
    def format_planet_position(planet):
        """
        Format a Planet object for API response.

        Args:
            planet: Planet object

        Returns:
            dict: Planet data for API
        """
        return {
            'name': planet.name,
            'sign': planet.sign,
            'house': planet.house,
            'nakshatra': planet.nakshatra.name,
            'longitude': planet.longitude
        }

    @staticmethod
    def format_house_data(house):
        """
        Format a House object for API response.

        Args:
            house: House object

        Returns:
            dict: House data for API
        """
        return {
            'number': house.number,
            'sign': house.sign,
            'planets': house.get_planet_names()
        }

    @staticmethod
    def format_dasha_period(dasha_dict):
        """
        Format a dasha period dict for API response.

        Args:
            dasha_dict: Dictionary with 'planet', 'start', 'end'

        Returns:
            dict: Dasha period data for API
        """
        return {
            'planet': dasha_dict['planet'],
            'start': dasha_dict['start'].isoformat() if hasattr(dasha_dict['start'], 'isoformat') else str(dasha_dict['start']),
            'end': dasha_dict['end'].isoformat() if hasattr(dasha_dict['end'], 'isoformat') else str(dasha_dict['end'])
        }

    @staticmethod
    def format_chart(chart):
        """
        Format a complete VedicChart for API response.

        Args:
            chart: VedicChart object

        Returns:
            dict: Chart data for API (compatible with UI expectations)
        """
        # Format planets as object with planet codes as keys (for UI compatibility)
        planets_dict = {}
        for planet in chart.planets.values():
            planets_dict[planet.name] = {
                'sign': planet.sign,
                'house': planet.house,
                'nakshatra': planet.nakshatra.name,
                'longitude': planet.longitude
            }

        # Format dashas with start_date and end_date fields (for UI compatibility)
        dashas_list = []
        for dasha in chart.vimshottari_dasha[:10]:
            dashas_list.append({
                'planet': dasha['planet'],
                'start_date': dasha['start'].isoformat() if hasattr(dasha['start'], 'isoformat') else str(dasha['start']),
                'end_date': dasha['end'].isoformat() if hasattr(dasha['end'], 'isoformat') else str(dasha['end'])
            })

        return {
            'ascendant': chart.ascendant,
            'planets': planets_dict,
            'houses': [ChartResponseFormatter.format_house_data(h) for h in chart.houses.values()],
            'dashas': dashas_list,
            'yogas': [{'name': y['name'], 'description': y['description']} for y in chart.advanced_yogas]
        }

    @staticmethod
    def format_planet_detail(planet, chart):
        """
        Format detailed planet information including interpretation.

        Args:
            planet: Planet object
            chart: VedicChart object (for context)

        Returns:
            dict: Detailed planet data
        """
        from ..interpretations import get_detailed_planet_interpretation

        return {
            'name': planet.name,
            'sign': planet.sign,
            'house': planet.house,
            'nakshatra': planet.nakshatra.name,
            'longitude': planet.longitude,
            'interpretation': get_detailed_planet_interpretation(planet, chart)
        }


class CompatibilityResponseFormatter:
    """Formatter for compatibility data to API responses."""

    @staticmethod
    def format_compatibility(compatibility):
        """
        Format compatibility calculation for API response.

        Args:
            compatibility: Compatibility dict from calculate_compatibility()

        Returns:
            dict: Compatibility data for API (compatible with UI expectations)
        """
        detailed_analysis = compatibility.get('detailed_analysis', {})
        ashtakoota = compatibility.get('ashtakoota', {})

        # Use Ashtakoota scores for detailed_scores (UI expects score/max_score dicts)
        detailed_scores = {}
        for key, value in ashtakoota.items():
            if key != 'total' and isinstance(value, dict) and 'score' in value:
                detailed_scores[key] = {
                    'score': value['score'],
                    'max_score': value['max_score']
                }

        return {
            'total_score': compatibility.get('overall_score', 0),
            'score': compatibility.get('overall_score', 0),  # Keep for backward compatibility
            'description': compatibility.get('description', ''),
            'detailed_scores': detailed_scores,
            'details': detailed_analysis
        }

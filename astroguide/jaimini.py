from .data.planet_constants import KARAKA_NAMES

class JaiminiChart:
    def __init__(self, vedic_chart):
        self.vedic_chart = vedic_chart
        self.chara_karakas = self.calculate_chara_karakas()
        self.pada_lagna = self.calculate_pada_lagna()
        self.upapada_lagna = self.calculate_upapada_lagna()

    def calculate_chara_karakas(self):
        # Sort planets by longitude, excluding Rahu and Ketu
        sorted_planets = sorted(
            [p for p in self.vedic_chart.planets.values() if p.name not in ['RA', 'KE']],
            key=lambda x: x.longitude,
            reverse=True
        )

        karakas = {}
        for i, planet in enumerate(sorted_planets):
            if i < len(KARAKA_NAMES):
                karakas[KARAKA_NAMES[i]] = planet.name

        return karakas

    def calculate_pada_lagna(self):
        asc_lord = self.get_sign_lord(self.vedic_chart.ascendant)
        asc_lord_pos = self.vedic_chart.planets[asc_lord].longitude
        pada_lagna = (asc_lord_pos - self.vedic_chart.ascendant + 360) % 360
        return pada_lagna

    def calculate_upapada_lagna(self):
        # Simplified calculation, actual method is more complex
        twelfth_house_cusp = self.vedic_chart.houses[12].longitude
        twelfth_lord = self.get_sign_lord(twelfth_house_cusp)
        twelfth_lord_pos = self.vedic_chart.planets[twelfth_lord].longitude
        upapada_lagna = (twelfth_lord_pos - twelfth_house_cusp + 360) % 360
        return upapada_lagna

    @staticmethod
    def get_sign_lord(longitude):
        """Get the ruling planet of a sign from longitude."""
        from .data.zodiac import get_sign_from_longitude, get_sign_ruler
        sign = get_sign_from_longitude(longitude)
        return get_sign_ruler(sign)
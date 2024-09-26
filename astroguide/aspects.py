class Aspect:
    def __init__(self, planet1, planet2, aspect_type):
        self.planet1 = planet1
        self.planet2 = planet2
        self.aspect_type = aspect_type

def calculate_aspects(planets):
    aspects = []
    for p1 in planets.values():
        for p2 in planets.values():
            if p1.name < p2.name:  # Avoid duplicates
                diff = abs(p1.longitude - p2.longitude)
                diff = min(diff, 360 - diff)
                if 0 <= diff < 10:
                    aspects.append(Aspect(p1, p2, "Conjunction"))
                elif 170 < diff <= 180:
                    aspects.append(Aspect(p1, p2, "Opposition"))
                elif 85 < diff < 95:
                    aspects.append(Aspect(p1, p2, "Square"))
                elif 115 < diff < 125:
                    aspects.append(Aspect(p1, p2, "Trine"))
    return aspects
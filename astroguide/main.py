
from datetime import datetime, timedelta
import pytz
from .chart import VedicChart
from .interpretations.chart_interpreter import interpret_chart
from .drawing import draw_north_indian_chart, draw_south_indian_chart
from .compatibility import calculate_compatibility
from dotenv import load_dotenv

load_dotenv()  # take environment variables from .env.

def main():
    # Example usage

    date = datetime(1990, 5, 15, 14, 30, tzinfo=pytz.UTC)
    lat, lon = 28.6139, 77.2090  # New Delhi
    chart = VedicChart(date, lat, lon, 'Asia/Kolkata')
    
    # Generate chart interpretations
    interpretation = interpret_chart(chart)
    
    # Print interpretations
    for key, value in interpretation.items():
        if isinstance(value, list):
            print(f"\n{key.capitalize()}:")
            for item in value:
                print(f"- {item}")
        else:
            print(f"\n{key.capitalize()}: {value}")
    
    # Draw charts
    draw_north_indian_chart(chart, 'north_indian_chart.png')
    draw_south_indian_chart(chart, 'south_indian_chart.png')
    
    # Print Shadbala
    print("\nShadbala (Planetary Strengths):")
    for planet, strength in chart.shadbala.items():
        print(f"{planet}: {strength:.2f}")

    detailed_interpretations = chart.get_detailed_interpretations()
    for planet, interpretation in detailed_interpretations.items():
        print(f"\n{planet}:")
        print(interpretation)

    print("\nAdvanced Yogas:")
    for yoga in chart.advanced_yogas:
        print(f"{yoga['name']}: {yoga['description']}")

    print("\nVimshottari Dasha Periods:")
    for dasha in chart.vimshottari_dasha[:5]:  # Show first 5 dasha periods
        print(f"{dasha['planet']} dasha from {dasha['start'].date()} to {dasha['end'].date()}")

    future_date = datetime.now() + timedelta(days=365)  # One year from now
    print(f"\nTransit Interpretations for {future_date.date()}:")
    future_transits = chart.calculate_future_transits(future_date)
    for interpretation in future_transits:
        print(f"- {interpretation}")

    # Jaimini analysis
    jaimini_analysis = chart.get_jaimini_analysis()
    print("\nJaimini Analysis:")
    for key, value in jaimini_analysis.items():
        print(f"{key}: {value}")

    # Calculate compatibility (example with a partner's chart)
    partner_date = datetime(1992, 8, 20, 10, 0, tzinfo=pytz.UTC)
    partner_chart = VedicChart(partner_date, lat, lon, 'Asia/Kolkata')
    compatibility = calculate_compatibility(chart, partner_chart)
    
    print("\nCompatibility Analysis:")
    print(f"Overall Score: {compatibility['overall_score']}")
    print(f"Description: {compatibility['description']}")


    # Define expert personalities
    expert_personalities = {
        "traditional": {
            "name": "Guruji Sharma",
            "style": "A traditional Vedic astrologer who speaks with authority and uses many Sanskrit terms.",
            "prompt": "You are Guruji Sharma, a traditional Vedic astrologer with decades of experience. You speak with authority and often use Sanskrit terms. Your interpretations are based on classical Vedic astrology texts. You believe in the power of remedies and often suggest them."
        },
        "modern": {
            "name": "Dr. Jyoti Kapoor",
            "style": "A modern astrologer who blends Vedic wisdom with contemporary psychology.",
            "prompt": "You are Dr. Jyoti Kapoor, a modern Vedic astrologer with a background in psychology. You interpret charts through a lens of personal growth and self-understanding. You use accessible language and relate astrological concepts to everyday life."
        },
        "scientific": {
            "name": "Rajesh Koothrappali, Ph.D.",
            "style": "An astrophysicist who approaches Vedic astrology from a scientific and skeptical perspective.",
            "prompt": "You are Dr. Rajesh Koothrappali, an astrophysicist who studies Vedic astrology from a scientific perspective. You're skeptical but curious. You often relate astrological concepts to astronomical phenomena and emphasize the psychological rather than predictive aspects of astrology."
        }
    }

    # Get expert interpretations
    print("\nExpert Interpretations:")
    query = "What are the most significant aspects of this chart and how might they influence the native's life?"
    for personality_type, personality in expert_personalities.items():
        interpretation = chart.get_expert_interpretation(personality, query)
        print(f"\n{personality_type.capitalize()} Interpretation:")
        print(interpretation)

if __name__ == "__main__":
    main()
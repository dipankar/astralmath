import argparse
from datetime import datetime
import pytz
from astralmath import VedicChart, calculate_compatibility

__version__ = "0.1.0"

def chart_command(args):
    """Generate a Vedic birth chart."""
    try:
        # Create datetime object
        birth_datetime = datetime(args.year, args.month, args.day, args.hour, args.minute, tzinfo=pytz.timezone(args.timezone))
        
        # Create chart
        chart_obj = VedicChart(birth_datetime, args.latitude, args.longitude, args.timezone)
        
        # Save chart visualization (drawing needs the optional 'viz' extra).
        try:
            from astralmath import draw_north_indian_chart
        except ImportError:
            print("Chart drawing requires matplotlib. Install it with: pip install astralmath[viz]")
            return
        draw_north_indian_chart(chart_obj, args.output)

        print(f"Chart generated successfully and saved to {args.output}")
    except Exception as e:
        print(f"Error generating chart: {str(e)}")

def planets_command(args):
    """Show planetary positions for a given birth date and location."""
    try:
        # Create datetime object
        birth_datetime = datetime(args.year, args.month, args.day, args.hour, args.minute, tzinfo=pytz.timezone(args.timezone))
        
        # Create chart
        chart = VedicChart(birth_datetime, args.latitude, args.longitude, args.timezone)
        
        # Display planetary positions
        print("Planetary Positions:")
        for planet in chart.planets.values():
            print(f"{planet.name}: Sign {planet.sign}, House {planet.house}, Nakshatra {planet.nakshatra.name}")
    except Exception as e:
        print(f"Error calculating planetary positions: {str(e)}")

def dashas_command(args):
    """Show Vimshottari dasha periods."""
    try:
        # Create datetime object
        birth_datetime = datetime(args.year, args.month, args.day, args.hour, args.minute, tzinfo=pytz.timezone(args.timezone))
        
        # Create chart
        chart = VedicChart(birth_datetime, args.latitude, args.longitude, args.timezone)
        
        # Display dasha periods
        print("Vimshottari Dasha Periods:")
        for dasha in chart.vimshottari_dasha[:10]:  # Show first 10 dasha periods
            print(f"{dasha['planet']} dasha from {dasha['start'].date()} to {dasha['end'].date()}")
    except Exception as e:
        print(f"Error calculating dasha periods: {str(e)}")

def compatibility_command(args):
    """Calculate compatibility between two charts."""
    try:
        # Create datetime objects
        birth_datetime1 = datetime(args.year1, args.month1, args.day1, args.hour1, args.minute1, tzinfo=pytz.timezone(args.timezone1))
        birth_datetime2 = datetime(args.year2, args.month2, args.day2, args.hour2, args.minute2, tzinfo=pytz.timezone(args.timezone2))
        
        # Create charts
        chart1 = VedicChart(birth_datetime1, args.latitude1, args.longitude1, args.timezone1)
        chart2 = VedicChart(birth_datetime2, args.latitude2, args.longitude2, args.timezone2)
        
        # Calculate compatibility
        compatibility = calculate_compatibility(chart1, chart2)
        
        # Display compatibility
        print(f"Compatibility Score: {compatibility['overall_score']:.2f}")
        print(f"Description: {compatibility['description']}")
    except Exception as e:
        print(f"Error calculating compatibility: {str(e)}")

def main():
    parser = argparse.ArgumentParser(description="AstralMath - Vedic Astrology Toolkit")
    parser.add_argument("-v", "--version", action="version", version=f"AstralMath v{__version__}")
    subparsers = parser.add_subparsers(help="Available commands", dest="command")

    # Chart command
    chart_parser = subparsers.add_parser("chart", help="Generate a Vedic birth chart")
    chart_parser.add_argument("--year", type=int, required=True, help="Birth year")
    chart_parser.add_argument("--month", type=int, required=True, help="Birth month")
    chart_parser.add_argument("--day", type=int, required=True, help="Birth day")
    chart_parser.add_argument("--hour", type=int, default=0, help="Birth hour")
    chart_parser.add_argument("--minute", type=int, default=0, help="Birth minute")
    chart_parser.add_argument("--latitude", type=float, required=True, help="Birth latitude")
    chart_parser.add_argument("--longitude", type=float, required=True, help="Birth longitude")
    chart_parser.add_argument("--timezone", type=str, default="UTC", help="Birth timezone")
    chart_parser.add_argument("--output", type=str, default="chart.png", help="Output file for chart visualization")
    chart_parser.set_defaults(func=chart_command)

    # Planets command
    planets_parser = subparsers.add_parser("planets", help="Show planetary positions")
    planets_parser.add_argument("--year", type=int, required=True, help="Birth year")
    planets_parser.add_argument("--month", type=int, required=True, help="Birth month")
    planets_parser.add_argument("--day", type=int, required=True, help="Birth day")
    planets_parser.add_argument("--hour", type=int, default=0, help="Birth hour")
    planets_parser.add_argument("--minute", type=int, default=0, help="Birth minute")
    planets_parser.add_argument("--latitude", type=float, required=True, help="Birth latitude")
    planets_parser.add_argument("--longitude", type=float, required=True, help="Birth longitude")
    planets_parser.add_argument("--timezone", type=str, default="UTC", help="Birth timezone")
    planets_parser.set_defaults(func=planets_command)

    # Dashas command
    dashas_parser = subparsers.add_parser("dashas", help="Show Vimshottari dasha periods")
    dashas_parser.add_argument("--year", type=int, required=True, help="Birth year")
    dashas_parser.add_argument("--month", type=int, required=True, help="Birth month")
    dashas_parser.add_argument("--day", type=int, required=True, help="Birth day")
    dashas_parser.add_argument("--hour", type=int, default=0, help="Birth hour")
    dashas_parser.add_argument("--minute", type=int, default=0, help="Birth minute")
    dashas_parser.add_argument("--latitude", type=float, required=True, help="Birth latitude")
    dashas_parser.add_argument("--longitude", type=float, required=True, help="Birth longitude")
    dashas_parser.add_argument("--timezone", type=str, default="UTC", help="Birth timezone")
    dashas_parser.set_defaults(func=dashas_command)

    # Compatibility command
    compatibility_parser = subparsers.add_parser("compatibility", help="Calculate compatibility between two charts")
    # First person
    compatibility_parser.add_argument("--year1", type=int, required=True, help="First person's birth year")
    compatibility_parser.add_argument("--month1", type=int, required=True, help="First person's birth month")
    compatibility_parser.add_argument("--day1", type=int, required=True, help="First person's birth day")
    compatibility_parser.add_argument("--hour1", type=int, default=0, help="First person's birth hour")
    compatibility_parser.add_argument("--minute1", type=int, default=0, help="First person's birth minute")
    compatibility_parser.add_argument("--latitude1", type=float, required=True, help="First person's birth latitude")
    compatibility_parser.add_argument("--longitude1", type=float, required=True, help="First person's birth longitude")
    compatibility_parser.add_argument("--timezone1", type=str, default="UTC", help="First person's birth timezone")
    # Second person
    compatibility_parser.add_argument("--year2", type=int, required=True, help="Second person's birth year")
    compatibility_parser.add_argument("--month2", type=int, required=True, help="Second person's birth month")
    compatibility_parser.add_argument("--day2", type=int, required=True, help="Second person's birth day")
    compatibility_parser.add_argument("--hour2", type=int, default=0, help="Second person's birth hour")
    compatibility_parser.add_argument("--minute2", type=int, default=0, help="Second person's birth minute")
    compatibility_parser.add_argument("--latitude2", type=float, required=True, help="Second person's birth latitude")
    compatibility_parser.add_argument("--longitude2", type=float, required=True, help="Second person's birth longitude")
    compatibility_parser.add_argument("--timezone2", type=str, default="UTC", help="Second person's birth timezone")
    compatibility_parser.set_defaults(func=compatibility_command)

    args = parser.parse_args()
    
    if hasattr(args, 'func'):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
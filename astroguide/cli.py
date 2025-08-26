import typer
from datetime import datetime
import pytz
from astroguide.chart import VedicChart
from astroguide.drawing import draw_north_indian_chart, draw_south_indian_chart

app = typer.Typer()

@app.command()
def chart(
    year: int = typer.Option(..., help="Birth year"),
    month: int = typer.Option(..., help="Birth month"),
    day: int = typer.Option(..., help="Birth day"),
    hour: int = typer.Option(0, help="Birth hour"),
    minute: int = typer.Option(0, help="Birth minute"),
    latitude: float = typer.Option(..., help="Birth latitude"),
    longitude: float = typer.Option(..., help="Birth longitude"),
    timezone: str = typer.Option("UTC", help="Birth timezone"),
    output: str = typer.Option("chart.png", help="Output file for chart visualization")
):
    """
    Generate a Vedic birth chart.
    """
    try:
        # Create datetime object
        birth_datetime = datetime(year, month, day, hour, minute, tzinfo=pytz.timezone(timezone))
        
        # Create chart
        chart = VedicChart(birth_datetime, latitude, longitude, timezone)
        
        # Save chart visualization
        draw_north_indian_chart(chart, output)
        
        typer.echo(f"Chart generated successfully and saved to {output}")
    except Exception as e:
        typer.echo(f"Error generating chart: {str(e)}", err=True)
        raise typer.Exit(code=1)

@app.command()
def planets(
    year: int = typer.Option(..., help="Birth year"),
    month: int = typer.Option(..., help="Birth month"),
    day: int = typer.Option(..., help="Birth day"),
    hour: int = typer.Option(0, help="Birth hour"),
    minute: int = typer.Option(0, help="Birth minute"),
    latitude: float = typer.Option(..., help="Birth latitude"),
    longitude: float = typer.Option(..., help="Birth longitude"),
    timezone: str = typer.Option("UTC", help="Birth timezone")
):
    """
    Show planetary positions for a given birth date and location.
    """
    try:
        # Create datetime object
        birth_datetime = datetime(year, month, day, hour, minute, tzinfo=pytz.timezone(timezone))
        
        # Create chart
        chart = VedicChart(birth_datetime, latitude, longitude, timezone)
        
        # Display planetary positions
        typer.echo("Planetary Positions:")
        for planet in chart.planets.values():
            typer.echo(f"{planet.name}: Sign {planet.sign}, House {planet.house}, Nakshatra {planet.nakshatra.name}")
    except Exception as e:
        typer.echo(f"Error calculating planetary positions: {str(e)}", err=True)
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
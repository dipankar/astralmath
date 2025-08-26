from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional, Dict, Any
import pytz
from astroguide import VedicChart, calculate_compatibility

app = FastAPI(
    title="AstroGuide API",
    description="A RESTful API for Vedic astrology calculations",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class BirthData(BaseModel):
    year: int
    month: int
    day: int
    hour: int = 0
    minute: int = 0
    latitude: float
    longitude: float
    timezone: str = "UTC"

class PlanetPosition(BaseModel):
    name: str
    sign: int
    house: int
    nakshatra: str
    longitude: float

class HouseData(BaseModel):
    number: int
    sign: int
    planets: List[str]

class DashaPeriod(BaseModel):
    planet: str
    start: str
    end: str

class ChartResponse(BaseModel):
    ascendant: float
    planets: List[PlanetPosition]
    houses: List[HouseData]
    dashas: List[DashaPeriod]

class CompatibilityRequest(BaseModel):
    person1: BirthData
    person2: BirthData

class CompatibilityResponse(BaseModel):
    score: float
    description: str
    details: Dict[str, Any]

class PlanetDetailResponse(BaseModel):
    name: str
    sign: int
    house: int
    nakshatra: str
    longitude: float
    interpretation: str

class ChartInterpretationResponse(BaseModel):
    ascendant: str
    planetary_positions: Dict[str, str]
    dashas: List[str]
    yogas: List[str]

@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Welcome to the AstroGuide API",
        "version": "0.1.0",
        "description": "A RESTful API for Vedic astrology calculations"
    }

@app.post("/chart", response_model=ChartResponse)
async def generate_chart(birth_data: BirthData):
    """Generate a Vedic birth chart."""
    try:
        # Validate timezone
        try:
            pytz.timezone(birth_data.timezone)
        except pytz.exceptions.UnknownTimeZoneError:
            raise HTTPException(status_code=400, detail="Invalid timezone")
        
        # Create datetime object
        birth_datetime = datetime(
            birth_data.year, birth_data.month, birth_data.day,
            birth_data.hour, birth_data.minute
        )
        
        # Create chart
        chart = VedicChart(
            birth_datetime, birth_data.latitude, birth_data.longitude, birth_data.timezone
        )
        
        # Prepare planet positions
        planet_positions = []
        for planet in chart.planets.values():
            planet_positions.append(PlanetPosition(
                name=planet.name,
                sign=planet.sign,
                house=planet.house,
                nakshatra=planet.nakshatra.name,
                longitude=planet.longitude
            ))
        
        # Prepare houses data
        houses_data = []
        for house_num, house in chart.houses.items():
            houses_data.append(HouseData(
                number=house.number,
                sign=house.sign,
                planets=[p.name for p in house.planets]
            ))
        
        # Prepare dashas
        dashas = []
        for dasha in chart.vimshottari_dasha[:10]:  # First 10 dashas
            dashas.append(DashaPeriod(
                planet=dasha['planet'],
                start=dasha['start'].isoformat(),
                end=dasha['end'].isoformat()
            ))
        
        return ChartResponse(
            ascendant=chart.ascendant,
            planets=planet_positions,
            houses=houses_data,
            dashas=dashas
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating chart: {str(e)}")

@app.post("/chart/interpretation", response_model=ChartInterpretationResponse)
async def get_chart_interpretation(birth_data: BirthData):
    """Get interpretation of a Vedic birth chart."""
    try:
        # Validate timezone
        try:
            pytz.timezone(birth_data.timezone)
        except pytz.exceptions.UnknownTimeZoneError:
            raise HTTPException(status_code=400, detail="Invalid timezone")
        
        # Create datetime object
        birth_datetime = datetime(
            birth_data.year, birth_data.month, birth_data.day,
            birth_data.hour, birth_data.minute
        )
        
        # Create chart
        chart = VedicChart(
            birth_datetime, birth_data.latitude, birth_data.longitude, birth_data.timezone
        )
        
        # Get interpretation
        interpretation = chart.get_detailed_interpretations()
        
        # Prepare response
        planetary_positions = {}
        for planet_name, interp in interpretation.items():
            planetary_positions[planet_name] = interp
        
        # Get dashas
        dashas = []
        for dasha in chart.vimshottari_dasha[:5]:  # First 5 dashas
            dashas.append(f"{dasha['planet']} dasha from {dasha['start'].date()} to {dasha['end'].date()}")
        
        # Get yogas
        yogas = []
        for yoga in chart.advanced_yogas:
            yogas.append(f"{yoga['name']}: {yoga['description']}")
        
        return ChartInterpretationResponse(
            ascendant=f"Your Ascendant (Lagna) is in sign {int(chart.ascendant / 30) + 1}",
            planetary_positions=planetary_positions,
            dashas=dashas,
            yogas=yogas
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting chart interpretation: {str(e)}")

@app.post("/planets/detail", response_model=List[PlanetDetailResponse])
async def get_planet_details(birth_data: BirthData):
    """Get detailed information about planets in a chart."""
    try:
        # Validate timezone
        try:
            pytz.timezone(birth_data.timezone)
        except pytz.exceptions.UnknownTimeZoneError:
            raise HTTPException(status_code=400, detail="Invalid timezone")
        
        # Create datetime object
        birth_datetime = datetime(
            birth_data.year, birth_data.month, birth_data.day,
            birth_data.hour, birth_data.minute
        )
        
        # Create chart
        chart = VedicChart(
            birth_datetime, birth_data.latitude, birth_data.longitude, birth_data.timezone
        )
        
        # Get detailed interpretations
        interpretations = chart.get_detailed_interpretations()
        
        # Prepare response
        planet_details = []
        for planet in chart.planets.values():
            planet_details.append(PlanetDetailResponse(
                name=planet.name,
                sign=planet.sign,
                house=planet.house,
                nakshatra=planet.nakshatra.name,
                longitude=planet.longitude,
                interpretation=interpretations.get(planet.name, "No interpretation available")
            ))
        
        return planet_details
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting planet details: {str(e)}")

@app.post("/compatibility", response_model=CompatibilityResponse)
async def calculate_compatibility_endpoint(data: CompatibilityRequest):
    """Calculate compatibility between two charts."""
    try:
        # Validate timezones
        try:
            pytz.timezone(data.person1.timezone)
            pytz.timezone(data.person2.timezone)
        except pytz.exceptions.UnknownTimeZoneError:
            raise HTTPException(status_code=400, detail="Invalid timezone")
        
        # Create datetime objects
        birth_datetime1 = datetime(
            data.person1.year, data.person1.month, data.person1.day,
            data.person1.hour, data.person1.minute
        )
        birth_datetime2 = datetime(
            data.person2.year, data.person2.month, data.person2.day,
            data.person2.hour, data.person2.minute
        )
        
        # Create charts
        chart1 = VedicChart(
            birth_datetime1, data.person1.latitude, data.person1.longitude, data.person1.timezone
        )
        chart2 = VedicChart(
            birth_datetime2, data.person2.latitude, data.person2.longitude, data.person2.timezone
        )
        
        # Calculate compatibility
        compatibility = calculate_compatibility(chart1, chart2)
        
        return CompatibilityResponse(
            score=compatibility["overall_score"],
            description=compatibility["description"],
            details=compatibility["detailed_analysis"]
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculating compatibility: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
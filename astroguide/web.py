from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime
from .services import ChartService, ChartResponseFormatter, CompatibilityResponseFormatter
from .calculations.transits import calculate_transits, interpret_transits

# Agent imports
from .agent.service import AgentService, AgentServiceError
from .agent.session import SessionExpiredError, SessionInvalidError
from .models.agent_models import (
    AgentSessionRequest, AgentSessionResponse,
    AgentChatRequest, AgentChatResponse,
    PersonasResponse, PersonaInfo,
    SessionValidateRequest, SessionValidateResponse,
    ChartSummary, UsageInfo, ChatMessage,
)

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

class PlanetData(BaseModel):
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
    start_date: str
    end_date: str

class YogaData(BaseModel):
    name: str
    description: str

class ChartResponse(BaseModel):
    ascendant: float
    planets: Dict[str, PlanetData]  # Changed to Dict for UI compatibility
    houses: List[HouseData]
    dashas: List[DashaPeriod]
    yogas: List[YogaData]

class CompatibilityRequest(BaseModel):
    person1: BirthData
    person2: BirthData

class DetailedScore(BaseModel):
    score: float
    max_score: float

class CompatibilityResponse(BaseModel):
    total_score: float
    score: float  # Keep for backward compatibility
    description: str
    detailed_scores: Dict[str, DetailedScore]
    details: Dict[str, Any]
    person1_chart: Optional[Dict[str, Any]] = None
    person2_chart: Optional[Dict[str, Any]] = None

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

# New Pydantic models for additional features
class AshtakavargaResponse(BaseModel):
    planet_scores: Dict[str, List[int]]  # Planet -> 12 house scores
    sarvashtakavarga: List[int]  # Total scores for each house
    interpretation: Dict[str, str]

class JaiminiResponse(BaseModel):
    chara_karakas: Dict[str, str]  # Karaka name -> Planet
    pada_lagna: float
    upapada_lagna: float
    interpretation: Dict[str, str]

class ShadbalaResponse(BaseModel):
    strengths: Dict[str, float]  # Planet -> total strength
    details: Dict[str, Dict[str, float]]  # Planet -> component strengths
    interpretation: Dict[str, str]

class TransitRequest(BaseModel):
    year: int
    month: int
    day: int
    hour: int = 0
    minute: int = 0
    latitude: float
    longitude: float
    timezone: str = "UTC"
    future_date: Optional[str] = None  # ISO format date string

class TransitPosition(BaseModel):
    sign: int
    house: int
    natal_sign: int
    aspect_to_natal: Optional[str] = None

class TransitResponse(BaseModel):
    transit_date: str
    positions: Dict[str, TransitPosition]
    interpretations: List[str]

class CurrentPositionsResponse(BaseModel):
    date: str
    positions: Dict[str, Dict[str, Any]]

class ExpertRequest(BaseModel):
    birth_data: BirthData
    query: str

class ExpertResponse(BaseModel):
    interpretation: str
    confidence: Optional[str] = None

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
        # Use service to create chart
        chart = ChartService.create_chart(
            year=birth_data.year,
            month=birth_data.month,
            day=birth_data.day,
            hour=birth_data.hour,
            minute=birth_data.minute,
            latitude=birth_data.latitude,
            longitude=birth_data.longitude,
            timezone_str=birth_data.timezone
        )

        # Format response (already in correct format for UI)
        formatted_data = ChartResponseFormatter.format_chart(chart)

        return ChartResponse(
            ascendant=formatted_data['ascendant'],
            planets={k: PlanetData(**v) for k, v in formatted_data['planets'].items()},
            houses=[HouseData(**h) for h in formatted_data['houses']],
            dashas=[DashaPeriod(**d) for d in formatted_data['dashas']],
            yogas=[YogaData(**y) for y in formatted_data['yogas']]
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating chart: {str(e)}")

@app.post("/chart/interpretation", response_model=ChartInterpretationResponse)
async def get_chart_interpretation(birth_data: BirthData):
    """Get interpretation of a Vedic birth chart."""
    try:
        # Use service to create chart
        chart = ChartService.create_chart(
            year=birth_data.year,
            month=birth_data.month,
            day=birth_data.day,
            hour=birth_data.hour,
            minute=birth_data.minute,
            latitude=birth_data.latitude,
            longitude=birth_data.longitude,
            timezone_str=birth_data.timezone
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
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting chart interpretation: {str(e)}")

@app.post("/planets/detail", response_model=List[PlanetDetailResponse])
async def get_planet_details(birth_data: BirthData):
    """Get detailed information about planets in a chart."""
    try:
        # Use service to create chart
        chart = ChartService.create_chart(
            year=birth_data.year,
            month=birth_data.month,
            day=birth_data.day,
            hour=birth_data.hour,
            minute=birth_data.minute,
            latitude=birth_data.latitude,
            longitude=birth_data.longitude,
            timezone_str=birth_data.timezone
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
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting planet details: {str(e)}")

@app.post("/compatibility", response_model=CompatibilityResponse)
async def calculate_compatibility_endpoint(data: CompatibilityRequest):
    """Calculate compatibility between two charts."""
    try:
        # Prepare chart data for service layer
        chart1_data = {
            'year': data.person1.year,
            'month': data.person1.month,
            'day': data.person1.day,
            'hour': data.person1.hour,
            'minute': data.person1.minute,
            'latitude': data.person1.latitude,
            'longitude': data.person1.longitude,
            'timezone_str': data.person1.timezone
        }
        chart2_data = {
            'year': data.person2.year,
            'month': data.person2.month,
            'day': data.person2.day,
            'hour': data.person2.hour,
            'minute': data.person2.minute,
            'latitude': data.person2.latitude,
            'longitude': data.person2.longitude,
            'timezone_str': data.person2.timezone
        }

        # Create charts for both persons
        chart1 = ChartService.create_chart(**chart1_data)
        chart2 = ChartService.create_chart(**chart2_data)

        # Calculate compatibility using service
        compatibility = ChartService.calculate_compatibility_for_charts(chart1_data, chart2_data)

        # Format response (already in correct format for UI)
        formatted_data = CompatibilityResponseFormatter.format_compatibility(compatibility)

        # Format chart data for UI
        person1_chart = ChartResponseFormatter.format_chart(chart1)
        person2_chart = ChartResponseFormatter.format_chart(chart2)

        return CompatibilityResponse(
            total_score=formatted_data['total_score'],
            score=formatted_data['score'],
            description=formatted_data['description'],
            detailed_scores={k: DetailedScore(**v) for k, v in formatted_data['detailed_scores'].items()},
            details=formatted_data['details'],
            person1_chart=person1_chart,
            person2_chart=person2_chart
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculating compatibility: {str(e)}")

@app.post("/ashtakavarga", response_model=AshtakavargaResponse)
async def get_ashtakavarga(birth_data: BirthData):
    """Get Ashtakavarga analysis for a birth chart."""
    try:
        chart = ChartService.create_chart(
            year=birth_data.year,
            month=birth_data.month,
            day=birth_data.day,
            hour=birth_data.hour,
            minute=birth_data.minute,
            latitude=birth_data.latitude,
            longitude=birth_data.longitude,
            timezone_str=birth_data.timezone
        )

        # Get ashtakavarga from chart
        ashtakavarga = chart.ashtakavarga

        # Calculate sarvashtakavarga (total for each house)
        sarvashtakavarga = [0] * 12
        for planet_scores in ashtakavarga.values():
            for i, score in enumerate(planet_scores):
                sarvashtakavarga[i] += score

        # Generate interpretations
        interpretation = {}
        for planet, scores in ashtakavarga.items():
            total = sum(scores)
            if total >= 30:
                interpretation[planet] = f"Strong placement with {total} points - favorable results expected"
            elif total >= 20:
                interpretation[planet] = f"Moderate placement with {total} points - mixed results"
            else:
                interpretation[planet] = f"Weak placement with {total} points - remedial measures suggested"

        return AshtakavargaResponse(
            planet_scores=ashtakavarga,
            sarvashtakavarga=sarvashtakavarga,
            interpretation=interpretation
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculating Ashtakavarga: {str(e)}")

@app.post("/jaimini", response_model=JaiminiResponse)
async def get_jaimini_analysis(birth_data: BirthData):
    """Get Jaimini astrology analysis."""
    try:
        chart = ChartService.create_chart(
            year=birth_data.year,
            month=birth_data.month,
            day=birth_data.day,
            hour=birth_data.hour,
            minute=birth_data.minute,
            latitude=birth_data.latitude,
            longitude=birth_data.longitude,
            timezone_str=birth_data.timezone
        )

        jaimini = chart.jaimini_chart

        # Generate interpretations for karakas
        karaka_meanings = {
            'Atmakaraka': 'Soul significator - represents self, desires, and life path',
            'Amatyakaraka': 'Minister significator - represents career and profession',
            'Bhratrukaraka': 'Sibling significator - represents siblings and courage',
            'Matrukaraka': 'Mother significator - represents mother and happiness',
            'Putrakaraka': 'Child significator - represents children and creativity',
            'Gnatikaraka': 'Relative significator - represents relatives and obstacles',
            'Darakaraka': 'Spouse significator - represents spouse and partnerships'
        }

        interpretation = {}
        for karaka, planet in jaimini.chara_karakas.items():
            if karaka in karaka_meanings:
                interpretation[karaka] = f"{planet} is your {karaka}. {karaka_meanings[karaka]}"

        return JaiminiResponse(
            chara_karakas=jaimini.chara_karakas,
            pada_lagna=jaimini.pada_lagna,
            upapada_lagna=jaimini.upapada_lagna,
            interpretation=interpretation
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculating Jaimini analysis: {str(e)}")

@app.post("/shadbala", response_model=ShadbalaResponse)
async def get_shadbala(birth_data: BirthData):
    """Get Shadbala (six-fold planetary strength) analysis."""
    try:
        chart = ChartService.create_chart(
            year=birth_data.year,
            month=birth_data.month,
            day=birth_data.day,
            hour=birth_data.hour,
            minute=birth_data.minute,
            latitude=birth_data.latitude,
            longitude=birth_data.longitude,
            timezone_str=birth_data.timezone
        )

        shadbala = chart.shadbala

        # Generate detailed breakdown and interpretation
        details = {}
        interpretation = {}

        for planet, strength in shadbala.items():
            # Simplified breakdown (actual implementation may vary)
            details[planet] = {
                'total': strength,
                'positional': strength * 0.4,  # Approximate components
                'directional': strength * 0.3,
                'temporal': strength * 0.3
            }

            if strength >= 40:
                interpretation[planet] = f"Very strong ({strength:.1f}) - Planet gives excellent results"
            elif strength >= 30:
                interpretation[planet] = f"Strong ({strength:.1f}) - Planet gives good results"
            elif strength >= 20:
                interpretation[planet] = f"Moderate ({strength:.1f}) - Planet gives mixed results"
            else:
                interpretation[planet] = f"Weak ({strength:.1f}) - Planet may need strengthening"

        return ShadbalaResponse(
            strengths=shadbala,
            details=details,
            interpretation=interpretation
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculating Shadbala: {str(e)}")

@app.post("/transits", response_model=TransitResponse)
async def get_transits(data: TransitRequest):
    """Get planetary transit analysis."""
    try:
        # Create natal chart
        chart = ChartService.create_chart(
            year=data.year,
            month=data.month,
            day=data.day,
            hour=data.hour,
            minute=data.minute,
            latitude=data.latitude,
            longitude=data.longitude,
            timezone_str=data.timezone
        )

        # Determine transit date
        if data.future_date:
            transit_date = datetime.fromisoformat(data.future_date)
        else:
            transit_date = datetime.now()

        # Calculate transits
        transits = calculate_transits(chart, transit_date)
        interpretations = interpret_transits(chart, transits)

        # Build response with natal comparison
        positions = {}
        for planet, transit in transits.items():
            positions[planet] = TransitPosition(
                sign=transit['sign'],
                house=transit['house'],
                natal_sign=chart.planets[planet].sign,
                aspect_to_natal=None  # Could add aspect calculation here
            )

        return TransitResponse(
            transit_date=transit_date.isoformat(),
            positions=positions,
            interpretations=interpretations
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculating transits: {str(e)}")

@app.get("/planets/current", response_model=CurrentPositionsResponse)
async def get_current_positions(lat: float = 0.0, lon: float = 0.0):
    """Get current planetary positions."""
    try:
        import swisseph as swe
        from .data.nakshatras_data import NAKSHATRAS

        now = datetime.now()
        jd = swe.julday(now.year, now.month, now.day,
                        now.hour + now.minute/60.0)

        # Get ayanamsa
        ayanamsa = swe.get_ayanamsa(jd)

        planet_mappings = {
            'SU': ('Sun', swe.SUN),
            'MO': ('Moon', swe.MOON),
            'MA': ('Mars', swe.MARS),
            'ME': ('Mercury', swe.MERCURY),
            'JU': ('Jupiter', swe.JUPITER),
            'VE': ('Venus', swe.VENUS),
            'SA': ('Saturn', swe.SATURN),
            'RA': ('Rahu', swe.MEAN_NODE)
        }

        sign_names = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo',
                      'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']

        positions = {}
        for code, (name, swe_planet) in planet_mappings.items():
            longitude = swe.calc_ut(jd, swe_planet)[0][0]
            sidereal_long = (longitude - ayanamsa + 360) % 360
            sign_num = int(sidereal_long / 30)
            degree_in_sign = sidereal_long % 30
            nakshatra_num = int(sidereal_long / (360/27))

            positions[code] = {
                'name': name,
                'longitude': round(sidereal_long, 2),
                'sign': sign_names[sign_num],
                'sign_num': sign_num + 1,
                'degree': round(degree_in_sign, 2),
                'nakshatra': NAKSHATRAS[nakshatra_num]['name'] if nakshatra_num < len(NAKSHATRAS) else 'Unknown'
            }

        # Add Ketu (opposite to Rahu)
        rahu_long = positions['RA']['longitude']
        ketu_long = (rahu_long + 180) % 360
        ketu_sign = int(ketu_long / 30)
        ketu_nak = int(ketu_long / (360/27))
        positions['KE'] = {
            'name': 'Ketu',
            'longitude': round(ketu_long, 2),
            'sign': sign_names[ketu_sign],
            'sign_num': ketu_sign + 1,
            'degree': round(ketu_long % 30, 2),
            'nakshatra': NAKSHATRAS[ketu_nak]['name'] if ketu_nak < len(NAKSHATRAS) else 'Unknown'
        }

        return CurrentPositionsResponse(
            date=now.isoformat(),
            positions=positions
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting current positions: {str(e)}")

@app.post("/expert/interpret", response_model=ExpertResponse)
async def get_expert_interpretation(data: ExpertRequest):
    """Get AI-powered expert interpretation of a chart."""
    try:
        import os
        if not os.getenv('OPENAI_API_KEY'):
            return ExpertResponse(
                interpretation="AI interpretation requires an OpenAI API key. Please set the OPENAI_API_KEY environment variable.",
                confidence="N/A"
            )

        chart = ChartService.create_chart(
            year=data.birth_data.year,
            month=data.birth_data.month,
            day=data.birth_data.day,
            hour=data.birth_data.hour,
            minute=data.birth_data.minute,
            latitude=data.birth_data.latitude,
            longitude=data.birth_data.longitude,
            timezone_str=data.birth_data.timezone
        )

        # Use the LLM interface
        expert_personality = {
            "name": "Vedic Astrology Expert",
            "style": "Traditional yet accessible",
            "expertise": ["Birth chart analysis", "Dasha interpretation", "Yoga identification"]
        }

        interpretation = chart.get_expert_interpretation(expert_personality, data.query)

        return ExpertResponse(
            interpretation=interpretation,
            confidence="Based on traditional Vedic principles"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting expert interpretation: {str(e)}")

# ============================================================
# Agent Endpoints
# ============================================================

@app.get("/agent/personas", response_model=PersonasResponse)
async def get_agent_personas():
    """Get list of available astrologer personas."""
    try:
        personas = AgentService.get_personas()
        return PersonasResponse(
            personas=[PersonaInfo(**p) for p in personas]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting personas: {str(e)}")


@app.post("/agent/session", response_model=AgentSessionResponse)
async def create_agent_session(request: AgentSessionRequest):
    """
    Create a new agent session with embedded chart context.

    This creates a JWT token containing the birth chart data and selected persona,
    which is used for subsequent chat requests.
    """
    try:
        result = AgentService.create_session(
            birth_data={
                "year": request.birth_data.year,
                "month": request.birth_data.month,
                "day": request.birth_data.day,
                "hour": request.birth_data.hour,
                "minute": request.birth_data.minute,
                "latitude": request.birth_data.latitude,
                "longitude": request.birth_data.longitude,
                "timezone": request.birth_data.timezone,
            },
            persona_id=request.persona_id,
        )

        return AgentSessionResponse(
            session_token=result["session_token"],
            chart_summary=ChartSummary(**result["chart_summary"]),
            persona=PersonaInfo(**result["persona"]),
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating session: {str(e)}")


@app.post("/agent/chat", response_model=AgentChatResponse)
async def agent_chat(request: AgentChatRequest):
    """
    Send a message to the AI astrology agent.

    The agent uses a 4-stage DSPy pipeline:
    1. Classify the question type
    2. Extract relevant chart data
    3. Analyze the chart
    4. Generate a persona-appropriate response
    """
    try:
        # Convert ChatMessage models to dicts
        history = [
            {"role": msg.role, "content": msg.content}
            for msg in request.conversation_history
        ]

        result = AgentService.chat(
            session_token=request.session_token,
            message=request.message,
            conversation_history=history,
            use_full_pipeline=request.use_full_pipeline,
        )

        return AgentChatResponse(
            response=result["response"],
            follow_ups=result.get("follow_ups", []),
            category=result.get("category", "general"),
            insights=result.get("insights", []),
            session_token=result["session_token"],
            usage=UsageInfo(**result["usage"]),
        )
    except SessionExpiredError:
        raise HTTPException(
            status_code=401,
            detail="Session has expired. Please create a new session."
        )
    except SessionInvalidError as e:
        raise HTTPException(status_code=401, detail=str(e))
    except AgentServiceError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")


@app.post("/agent/session/validate", response_model=SessionValidateResponse)
async def validate_agent_session(request: SessionValidateRequest):
    """Validate a session token and return status."""
    try:
        result = AgentService.validate_session(request.session_token)

        if result["valid"]:
            return SessionValidateResponse(
                valid=True,
                persona_id=result.get("persona_id"),
                usage=UsageInfo(**result["usage"]) if result.get("usage") else None,
            )
        else:
            return SessionValidateResponse(
                valid=False,
                error=result.get("error", "Session invalid"),
            )
    except Exception as e:
        return SessionValidateResponse(
            valid=False,
            error=str(e),
        )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
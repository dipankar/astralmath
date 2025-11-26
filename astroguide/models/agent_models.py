"""
Pydantic models for the Agent API endpoints.
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime


class BirthDataInput(BaseModel):
    """Birth data for chart generation."""
    year: int = Field(..., ge=1900, le=2100, description="Birth year")
    month: int = Field(..., ge=1, le=12, description="Birth month")
    day: int = Field(..., ge=1, le=31, description="Birth day")
    hour: int = Field(..., ge=0, le=23, description="Birth hour (24h format)")
    minute: int = Field(..., ge=0, le=59, description="Birth minute")
    latitude: float = Field(..., ge=-90, le=90, description="Birth latitude")
    longitude: float = Field(..., ge=-180, le=180, description="Birth longitude")
    timezone: str = Field(..., description="Timezone string (e.g., 'Asia/Kolkata')")


class ChatMessage(BaseModel):
    """Single message in conversation history."""
    role: str = Field(..., description="Message role: 'user' or 'assistant'")
    content: str = Field(..., description="Message content")
    timestamp: Optional[datetime] = Field(None, description="Message timestamp")


class ChartSummary(BaseModel):
    """Brief summary of a birth chart."""
    ascendant: str = Field(..., description="Ascendant sign")
    ascendant_degree: float = Field(..., description="Ascendant degree")
    sun_sign: str = Field(..., description="Sun sign")
    moon_sign: str = Field(..., description="Moon sign")
    moon_nakshatra: str = Field(..., description="Moon nakshatra")
    current_dasha: str = Field(..., description="Current mahadasha planet")
    yoga_count: int = Field(..., description="Number of yogas detected")


class UsageInfo(BaseModel):
    """Session usage information."""
    requests_used: int = Field(0, description="Number of requests made")
    tokens_used: int = Field(0, description="Estimated tokens consumed")
    requests_remaining: int = Field(..., description="Requests remaining in session")
    tokens_remaining: int = Field(..., description="Tokens remaining in session")


class PersonaInfo(BaseModel):
    """Astrologer persona information."""
    id: str = Field(..., description="Persona ID")
    name: str = Field(..., description="Persona name")
    title: str = Field(..., description="Persona title/role")
    avatar: Optional[str] = Field(None, description="Avatar identifier")
    color: Optional[str] = Field(None, description="Theme color hex code")
    style: str = Field(..., description="Communication style description")
    expertise: List[str] = Field(default_factory=list, description="Areas of expertise")


# Request Models

class AgentSessionRequest(BaseModel):
    """Request to create a new agent session."""
    birth_data: BirthDataInput = Field(..., description="Birth information")
    persona_id: str = Field("modern", description="Selected astrologer persona ID")

    model_config = {
        "json_schema_extra": {
            "example": {
                "birth_data": {
                    "year": 1990,
                    "month": 5,
                    "day": 15,
                    "hour": 14,
                    "minute": 30,
                    "latitude": 28.6139,
                    "longitude": 77.2090,
                    "timezone": "Asia/Kolkata"
                },
                "persona_id": "traditional"
            }
        }
    }


class AgentChatRequest(BaseModel):
    """Request to send a message to the agent."""
    session_token: str = Field(..., description="JWT session token")
    message: str = Field(..., min_length=1, max_length=2000, description="User's question")
    conversation_history: List[ChatMessage] = Field(
        default_factory=list,
        max_length=50,
        description="Previous conversation messages"
    )
    use_full_pipeline: bool = Field(
        True,
        description="Use full 4-stage pipeline (True) or simple response (False)"
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "session_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "message": "What career path suits my chart best?",
                "conversation_history": [],
                "use_full_pipeline": True
            }
        }
    }


class SessionValidateRequest(BaseModel):
    """Request to validate a session token."""
    session_token: str = Field(..., description="JWT session token to validate")


class PersonaSwitchRequest(BaseModel):
    """Request to switch persona in existing session."""
    session_token: str = Field(..., description="Current session token")
    persona_id: str = Field(..., description="New persona ID to switch to")


# Response Models

class AgentSessionResponse(BaseModel):
    """Response for session creation."""
    session_token: str = Field(..., description="JWT session token")
    chart_summary: ChartSummary = Field(..., description="Brief chart summary")
    persona: PersonaInfo = Field(..., description="Selected persona info")


class AgentChatResponse(BaseModel):
    """Response from agent chat."""
    response: str = Field(..., description="Agent's response")
    follow_ups: List[str] = Field(
        default_factory=list,
        description="Suggested follow-up questions"
    )
    category: str = Field(..., description="Question category detected")
    insights: List[str] = Field(
        default_factory=list,
        description="Key insights from analysis"
    )
    session_token: str = Field(..., description="Updated session token")
    usage: UsageInfo = Field(..., description="Updated usage information")


class PersonasResponse(BaseModel):
    """Response listing available personas."""
    personas: List[PersonaInfo] = Field(..., description="List of available personas")


class SessionValidateResponse(BaseModel):
    """Response for session validation."""
    valid: bool = Field(..., description="Whether session is valid")
    persona_id: Optional[str] = Field(None, description="Current persona ID")
    usage: Optional[UsageInfo] = Field(None, description="Usage info if valid")
    error: Optional[str] = Field(None, description="Error message if invalid")


class AgentErrorResponse(BaseModel):
    """Error response for agent endpoints."""
    error: str = Field(..., description="Error type")
    message: str = Field(..., description="Error message")
    retry_after: Optional[int] = Field(None, description="Seconds to wait before retry")

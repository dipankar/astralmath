"""
JWT-based Session Manager for the Astrology Agent.

Provides stateless session management by embedding chart context
and usage tracking in encrypted JWT tokens.
"""

import os
import jwt
import secrets
from datetime import datetime, timedelta, timezone
from typing import Dict, Any, Optional


class SessionError(Exception):
    """Base exception for session errors."""

    pass


class SessionExpiredError(SessionError):
    """Session token has expired."""

    pass


class SessionInvalidError(SessionError):
    """Session token is invalid."""

    pass


class SessionManager:
    """
    JWT-based stateless session management.

    Sessions contain:
    - Compact chart data (essential positions only)
    - Selected persona ID
    - Usage counters (requests, tokens)
    - Expiration timestamp

    This allows the agent to be stateless while maintaining
    chart context across multiple requests.
    """

    # Configuration - can be overridden via environment variables
    SECRET_KEY = os.getenv("AGENT_SECRET_KEY", secrets.token_hex(32))
    TOKEN_TTL_HOURS = int(os.getenv("AGENT_SESSION_TTL_HOURS", "24"))
    MAX_REQUESTS = int(os.getenv("AGENT_MAX_REQUESTS", "100"))
    MAX_TOKENS = int(os.getenv("AGENT_MAX_TOKENS", "100000"))
    ALGORITHM = "HS256"

    @classmethod
    def create_session(
        cls,
        chart_data: Dict[str, Any],
        persona_id: str,
        birth_data: Optional[Dict[str, Any]] = None,
    ) -> str:
        """
        Create a new session token with embedded chart context.

        Args:
            chart_data: Full chart data from VedicChart.prepare_chart_data()
            persona_id: Selected astrologer persona ID
            birth_data: Optional birth data for reference

        Returns:
            JWT token string
        """
        compact_chart = cls._compact_chart(chart_data)

        payload = {
            "chart": compact_chart,
            "persona": persona_id,
            "birth": cls._compact_birth_data(birth_data) if birth_data else None,
            "usage": {"requests": 0, "tokens": 0},
            "exp": datetime.now(timezone.utc) + timedelta(hours=cls.TOKEN_TTL_HOURS),
            "iat": datetime.now(timezone.utc),
        }

        return jwt.encode(payload, cls.SECRET_KEY, algorithm=cls.ALGORITHM)

    @classmethod
    def decode_session(cls, token: str) -> Dict[str, Any]:
        """
        Decode and validate a session token.

        Args:
            token: JWT token string

        Returns:
            Decoded payload dictionary

        Raises:
            SessionExpiredError: Token has expired
            SessionInvalidError: Token is malformed or invalid
        """
        try:
            payload = jwt.decode(token, cls.SECRET_KEY, algorithms=[cls.ALGORITHM])
            return payload
        except jwt.ExpiredSignatureError:
            raise SessionExpiredError("Session has expired. Please create a new session.")
        except jwt.InvalidTokenError as e:
            raise SessionInvalidError(f"Invalid session token: {str(e)}")

    @classmethod
    def update_session(
        cls, token: str, tokens_used: int = 0, extend_ttl: bool = True
    ) -> str:
        """
        Update session usage and optionally extend TTL.

        Args:
            token: Current session token
            tokens_used: Number of LLM tokens consumed
            extend_ttl: Whether to extend the expiration

        Returns:
            New JWT token with updated data
        """
        payload = cls.decode_session(token)

        # Update usage
        payload["usage"]["requests"] += 1
        payload["usage"]["tokens"] += tokens_used

        # Extend TTL if requested
        if extend_ttl:
            payload["exp"] = datetime.now(timezone.utc) + timedelta(hours=cls.TOKEN_TTL_HOURS)

        # Re-encode with same claims
        return jwt.encode(payload, cls.SECRET_KEY, algorithm=cls.ALGORITHM)

    @classmethod
    def check_limits(cls, token: str) -> tuple[bool, str]:
        """
        Check if session is within usage limits.

        Args:
            token: Session token

        Returns:
            Tuple of (is_within_limits, error_message)
        """
        try:
            payload = cls.decode_session(token)
            usage = payload.get("usage", {})

            if usage.get("requests", 0) >= cls.MAX_REQUESTS:
                return False, f"Request limit ({cls.MAX_REQUESTS}) exceeded"
            if usage.get("tokens", 0) >= cls.MAX_TOKENS:
                return False, f"Token limit ({cls.MAX_TOKENS}) exceeded"

            return True, ""
        except SessionError as e:
            return False, str(e)

    @classmethod
    def get_usage(cls, token: str) -> Dict[str, Any]:
        """Get current usage statistics from session."""
        payload = cls.decode_session(token)
        usage = payload.get("usage", {"requests": 0, "tokens": 0})

        return {
            "requests_used": usage.get("requests", 0),
            "tokens_used": usage.get("tokens", 0),
            "requests_remaining": max(0, cls.MAX_REQUESTS - usage.get("requests", 0)),
            "tokens_remaining": max(0, cls.MAX_TOKENS - usage.get("tokens", 0)),
        }

    @classmethod
    def _compact_chart(cls, chart_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Compact chart data to essential information for token embedding.

        Reduces token size while preserving data needed for consultations.
        """
        compact = {
            "asc": chart_data.get("ascendant"),
            "planets": {},
            "houses": {},
            "dashas": [],
            "yogas": [],
        }

        # Compact planet data
        planets = chart_data.get("planets", {})
        for code, data in planets.items():
            if isinstance(data, dict):
                compact["planets"][code] = {
                    "s": data.get("sign"),  # sign number
                    "h": data.get("house"),  # house number
                    "n": data.get("nakshatra", ""),  # nakshatra name (truncated)
                }

        # Compact house data
        houses = chart_data.get("houses", {})
        for num, data in houses.items():
            if isinstance(data, dict):
                compact["houses"][str(num)] = {
                    "s": data.get("sign"),
                    "p": data.get("planets", []),  # planet names in house
                }

        # First 5 dasha periods (just planet names)
        dashas = chart_data.get("dashas", [])
        if dashas:
            for d in dashas[:5]:
                if isinstance(d, str):
                    # Format: "Planet from date to date"
                    compact["dashas"].append(d.split()[0] if d else "")
                elif isinstance(d, dict):
                    compact["dashas"].append(d.get("planet", ""))

        # Top 5 yoga names
        yogas = chart_data.get("yogas", [])
        for y in yogas[:5]:
            if isinstance(y, str):
                name = y.split(":")[0] if ":" in y else y
                compact["yogas"].append(name[:30])  # Truncate long names

        return compact

    @classmethod
    def _compact_birth_data(cls, birth_data: Dict[str, Any]) -> Dict[str, Any]:
        """Compact birth data for token."""
        if not birth_data:
            return {}
        return {
            "y": birth_data.get("year"),
            "m": birth_data.get("month"),
            "d": birth_data.get("day"),
            "h": birth_data.get("hour"),
            "min": birth_data.get("minute"),
            "lat": round(birth_data.get("latitude", 0), 4),
            "lon": round(birth_data.get("longitude", 0), 4),
            "tz": birth_data.get("timezone", ""),
        }

    @classmethod
    def expand_chart(cls, compact: Dict[str, Any]) -> str:
        """
        Expand compact chart data back to a readable format for LLM.

        Args:
            compact: Compact chart dictionary from session

        Returns:
            Formatted string representation of the chart
        """
        lines = []

        # Ascendant
        asc = compact.get("asc")
        if asc:
            sign_num = int(asc / 30) + 1
            lines.append(f"Ascendant: {asc:.2f} degrees (Sign {sign_num})")

        # Planets
        lines.append("\nPlanetary Positions:")
        planets = compact.get("planets", {})
        planet_names = {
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
        for code, data in planets.items():
            name = planet_names.get(code, code)
            sign = data.get("s", "?")
            house = data.get("h", "?")
            nakshatra = data.get("n", "")
            lines.append(f"  {name}: Sign {sign}, House {house}, Nakshatra: {nakshatra}")

        # Houses
        lines.append("\nHouse Occupancy:")
        houses = compact.get("houses", {})
        for num, data in sorted(houses.items(), key=lambda x: int(x[0])):
            planets_in = data.get("p", [])
            if planets_in:
                lines.append(f"  House {num} (Sign {data.get('s', '?')}): {', '.join(planets_in)}")

        # Dashas
        dashas = compact.get("dashas", [])
        if dashas:
            lines.append(f"\nCurrent Dasha sequence: {' -> '.join(dashas)}")

        # Yogas
        yogas = compact.get("yogas", [])
        if yogas:
            lines.append(f"\nActive Yogas: {', '.join(yogas)}")

        return "\n".join(lines)

    @classmethod
    def get_chart_summary(cls, compact: Dict[str, Any]) -> str:
        """
        Create a brief summary for question classification.

        Args:
            compact: Compact chart dictionary

        Returns:
            Short summary string
        """
        planets = compact.get("planets", {})
        asc = compact.get("asc", 0)
        asc_sign = int(asc / 30) + 1 if asc else "?"

        sun_sign = planets.get("SU", {}).get("s", "?")
        moon_sign = planets.get("MO", {}).get("s", "?")
        moon_nak = planets.get("MO", {}).get("n", "?")

        dashas = compact.get("dashas", [])
        current_dasha = dashas[0] if dashas else "Unknown"

        yogas = compact.get("yogas", [])
        yoga_count = len(yogas)

        return (
            f"Ascendant Sign {asc_sign}, Sun Sign {sun_sign}, Moon Sign {moon_sign} "
            f"(Nakshatra: {moon_nak}), Current Dasha: {current_dasha}, "
            f"{yoga_count} active yogas"
        )

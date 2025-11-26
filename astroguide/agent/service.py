"""
Agent Service - Main orchestration layer for the Astrology Agent.

Provides high-level methods for session management and chat processing,
integrating DSPy modules, session management, and chart services.
"""

import os
import logging
from typing import Dict, Any, List, Optional

import dspy

from .modules import VedicAstrologyAgent
from .session import SessionManager, SessionExpiredError, SessionInvalidError
from .personas import PERSONAS, get_persona, get_persona_list
from .chart_context import ChartContextFormatter
from ..services.chart_service import ChartService

logger = logging.getLogger(__name__)


class AgentServiceError(Exception):
    """Base exception for agent service errors."""
    pass


class ProviderNotConfiguredError(AgentServiceError):
    """LLM provider is not configured."""
    pass


class AgentService:
    """
    Main service for AI Astrology Agent operations.

    Provides:
    - Session creation with chart context
    - Chat message processing through DSPy pipeline
    - Persona management
    - Provider configuration
    """

    _agent: Optional[VedicAstrologyAgent] = None
    _configured: bool = False

    @classmethod
    def configure_provider(cls, provider: str = "openai", model: Optional[str] = None):
        """
        Configure the DSPy LLM provider.

        Args:
            provider: Provider name ("openai", "anthropic", "ollama")
            model: Model name override
        """
        provider = provider.lower()

        if provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ProviderNotConfiguredError("OPENAI_API_KEY not set")
            model = model or "gpt-4o"
            lm = dspy.LM(f"openai/{model}", api_key=api_key)

        elif provider == "anthropic":
            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise ProviderNotConfiguredError("ANTHROPIC_API_KEY not set")
            model = model or "claude-sonnet-4-20250514"
            lm = dspy.LM(f"anthropic/{model}", api_key=api_key)

        elif provider == "ollama":
            base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
            model = model or "llama3.1:8b"
            lm = dspy.LM(f"ollama_chat/{model}", api_base=base_url)

        else:
            raise ProviderNotConfiguredError(f"Unknown provider: {provider}")

        dspy.configure(lm=lm)
        cls._configured = True
        cls._agent = None  # Reset agent to use new config
        logger.info(f"Configured DSPy with {provider}/{model}")

    @classmethod
    def get_agent(cls) -> VedicAstrologyAgent:
        """
        Get or create the VedicAstrologyAgent instance.

        Returns:
            Configured VedicAstrologyAgent
        """
        if not cls._configured:
            # Auto-configure with OpenAI if available
            if os.getenv("OPENAI_API_KEY"):
                cls.configure_provider("openai")
            elif os.getenv("ANTHROPIC_API_KEY"):
                cls.configure_provider("anthropic")
            else:
                raise ProviderNotConfiguredError(
                    "No LLM provider configured. Set OPENAI_API_KEY or ANTHROPIC_API_KEY"
                )

        if cls._agent is None:
            cls._agent = VedicAstrologyAgent()

        return cls._agent

    @classmethod
    def create_session(
        cls,
        birth_data: Dict[str, Any],
        persona_id: str = "modern",
    ) -> Dict[str, Any]:
        """
        Create a new agent session with embedded chart context.

        Args:
            birth_data: Birth data dictionary with year, month, day, hour, minute,
                       latitude, longitude, timezone
            persona_id: Selected astrologer persona ID

        Returns:
            Dictionary with session_token, chart_summary, persona info
        """
        # Create chart using existing ChartService
        chart = ChartService.create_chart(
            year=birth_data["year"],
            month=birth_data["month"],
            day=birth_data["day"],
            hour=birth_data["hour"],
            minute=birth_data["minute"],
            latitude=birth_data["latitude"],
            longitude=birth_data["longitude"],
            timezone_str=birth_data["timezone"],
        )

        # Get chart data
        chart_data = chart.prepare_chart_data()

        # Create session token
        token = SessionManager.create_session(
            chart_data=chart_data,
            persona_id=persona_id,
            birth_data=birth_data,
        )

        # Get chart summary
        summary = ChartContextFormatter.create_summary(chart)

        # Get persona info
        persona = get_persona(persona_id)

        return {
            "session_token": token,
            "chart_summary": summary,
            "persona": {
                "id": persona["id"],
                "name": persona["name"],
                "title": persona["title"],
                "avatar": persona.get("avatar"),
                "color": persona.get("color"),
                "style": persona["style"],
                "expertise": persona.get("expertise", []),
            },
        }

    @classmethod
    def chat(
        cls,
        session_token: str,
        message: str,
        conversation_history: List[Dict[str, str]],
        use_full_pipeline: bool = True,
    ) -> Dict[str, Any]:
        """
        Process a chat message through the agent pipeline.

        Args:
            session_token: JWT session token
            message: User's message/question
            conversation_history: List of previous messages [{role, content}]
            use_full_pipeline: Whether to use full 4-stage pipeline

        Returns:
            Dictionary with response, follow_ups, category, updated session_token
        """
        # Check session limits
        within_limits, error_msg = SessionManager.check_limits(session_token)
        if not within_limits:
            raise AgentServiceError(error_msg)

        # Decode session
        session = SessionManager.decode_session(session_token)
        persona_id = session.get("persona", "modern")
        compact_chart = session.get("chart", {})

        # Get persona
        persona = get_persona(persona_id)

        # Expand chart data for LLM
        chart_data = SessionManager.expand_chart(compact_chart)
        chart_summary = SessionManager.get_chart_summary(compact_chart)

        # Format conversation history
        history_str = cls._format_history(conversation_history)

        # Get or create agent
        agent = cls.get_agent()

        # Run the pipeline
        try:
            result = agent(
                question=message,
                chart_data=chart_data,
                chart_summary=chart_summary,
                persona=persona,
                conversation_history=history_str,
                use_full_pipeline=use_full_pipeline,
            )
        except Exception as e:
            logger.error(f"Agent pipeline error: {e}")
            raise AgentServiceError(f"Failed to process message: {str(e)}")

        # Estimate tokens used (rough estimate based on response length)
        tokens_used = len(message.split()) * 2 + len(result.get("response", "").split()) * 2

        # Update session with usage
        updated_token = SessionManager.update_session(
            session_token, tokens_used=tokens_used
        )

        # Get updated usage
        usage = SessionManager.get_usage(updated_token)

        return {
            "response": result.get("response", ""),
            "follow_ups": result.get("follow_ups", []),
            "category": result.get("category", "general"),
            "insights": result.get("insights", []),
            "session_token": updated_token,
            "usage": usage,
        }

    @classmethod
    def switch_persona(cls, session_token: str, new_persona_id: str) -> Dict[str, Any]:
        """
        Switch the persona for an existing session.

        Args:
            session_token: Current session token
            new_persona_id: New persona to switch to

        Returns:
            Updated session info with new token
        """
        # Decode current session
        session = SessionManager.decode_session(session_token)

        # Verify persona exists
        if new_persona_id not in PERSONAS:
            raise AgentServiceError(f"Unknown persona: {new_persona_id}")

        # Update persona in session
        session["persona"] = new_persona_id

        # Create new token with updated persona
        # We need to recreate since JWT payload can't be partially updated
        new_token = SessionManager.create_session(
            chart_data={"chart": session.get("chart", {})},  # Wrap compact chart
            persona_id=new_persona_id,
            birth_data=session.get("birth"),
        )

        persona = get_persona(new_persona_id)

        return {
            "session_token": new_token,
            "persona": {
                "id": persona["id"],
                "name": persona["name"],
                "title": persona["title"],
                "style": persona["style"],
            },
        }

    @classmethod
    def get_personas(cls) -> List[Dict[str, Any]]:
        """Get list of available personas."""
        return get_persona_list()

    @classmethod
    def validate_session(cls, session_token: str) -> Dict[str, Any]:
        """
        Validate a session token and return status.

        Args:
            session_token: JWT session token

        Returns:
            Dictionary with valid status and usage info
        """
        try:
            session = SessionManager.decode_session(session_token)
            usage = SessionManager.get_usage(session_token)

            return {
                "valid": True,
                "persona_id": session.get("persona"),
                "usage": usage,
            }
        except SessionExpiredError:
            return {"valid": False, "error": "Session expired"}
        except SessionInvalidError as e:
            return {"valid": False, "error": str(e)}

    @classmethod
    def _format_history(cls, history: List[Dict[str, str]]) -> str:
        """
        Format conversation history for the LLM.

        Args:
            history: List of message dicts with 'role' and 'content'

        Returns:
            Formatted string representation
        """
        if not history:
            return "No previous conversation."

        lines = ["Previous conversation:"]
        for msg in history[-10:]:  # Last 10 messages max
            role = msg.get("role", "user")
            content = msg.get("content", "")
            prefix = "User" if role == "user" else "Astrologer"
            lines.append(f"\n{prefix}: {content}")

        return "\n".join(lines)

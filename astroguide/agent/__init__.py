"""
DSPy-based AI Astrology Agent package.

Provides a multi-persona conversational agent for Vedic astrology consultations.
"""

from .service import AgentService
from .personas import PERSONAS
from .session import SessionManager

__all__ = ['AgentService', 'PERSONAS', 'SessionManager']

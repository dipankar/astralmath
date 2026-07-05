"""
Centralized astrological reference data.

This module contains all hardcoded astrological data including:
- Zodiac signs and their rulers
- Planet dignities (exaltation, moolatrikona, debilitation)
- Nakshatra information
- Astrological constants
"""

from .zodiac import (
    SIGN_NAMES,
    SIGN_RULERS,
    EXALTATION_SIGNS,
    DEBILITATION_SIGNS,
    MOOLATRIKONA_SIGNS,
    OWN_SIGNS,
    get_sign_from_longitude,
    get_sign_name,
    get_sign_ruler
)

from .nakshatras_data import NAKSHATRAS, get_nakshatra_info

from .planet_constants import (
    PLANET_NAMES,
    DASHA_YEARS,
    DASHA_ORDER,
    KARAKA_NAMES,
    VARNA_MAP,
    VASYA_GROUPS,
    YONI_ANIMALS
)

__all__ = [
    # Zodiac
    'SIGN_NAMES',
    'SIGN_RULERS',
    'EXALTATION_SIGNS',
    'DEBILITATION_SIGNS',
    'MOOLATRIKONA_SIGNS',
    'OWN_SIGNS',
    'get_sign_from_longitude',
    'get_sign_name',
    'get_sign_ruler',
    # Nakshatras
    'NAKSHATRAS',
    'get_nakshatra_info',
    # Planets
    'PLANET_NAMES',
    'DASHA_YEARS',
    'DASHA_ORDER',
    'KARAKA_NAMES',
    'VARNA_MAP',
    'VASYA_GROUPS',
    'YONI_ANIMALS',
]

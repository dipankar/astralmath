"""AstralMath — the open-source, astronomy-driven engine for astrology.

The core (chart, planets, houses, nakshatras, aspects, yogas, compatibility,
interpretation) depends only on ``pyswisseph`` and ``pytz``. Heavier, optional
features are lazily loaded and gated behind extras::

    pip install astralmath           # core calculations
    pip install astralmath[viz]      # matplotlib chart drawing
    pip install astralmath[ai]       # LLM-powered interpretations
    pip install astralmath[web]      # FastAPI web API + real-time data
    pip install astralmath[all]      # everything
"""

from .chart import VedicChart
from .planets import Planet
from .houses import House
from .nakshatras import Nakshatra
from .aspects import Aspect
from .yoga import Yoga
from .compatibility import calculate_compatibility
from .interpretations.chart_interpreter import interpret_chart

__version__ = "0.1.0"

__all__ = [
    "VedicChart",
    "Planet",
    "House",
    "Nakshatra",
    "Aspect",
    "Yoga",
    "calculate_compatibility",
    "interpret_chart",
    "draw_north_indian_chart",
    "draw_south_indian_chart",
    "__version__",
]

# Lazy access to the drawing helpers (PEP 562) so `import astralmath` never
# requires matplotlib. The `viz` extra is only pulled in if you actually draw.
_LAZY_DRAWING = {"draw_north_indian_chart", "draw_south_indian_chart"}


def __getattr__(name):
    if name in _LAZY_DRAWING:
        try:
            from . import drawing
        except ImportError as exc:  # pragma: no cover - depends on install extras
            raise ImportError(
                f"'{name}' needs matplotlib. Install the drawing extra with: "
                "pip install astralmath[viz]"
            ) from exc
        return getattr(drawing, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

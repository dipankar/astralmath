"""
DSPy Signatures for the Vedic Astrology Agent.

These signatures define the structured input/output schemas for each stage
of the 4-stage pipeline: Classify -> Extract -> Analyze -> Respond
"""

import dspy


class ClassifyQuestion(dspy.Signature):
    """Classify an astrology question to determine relevant chart areas for analysis."""

    question: str = dspy.InputField(desc="The user's astrology question")
    chart_summary: str = dspy.InputField(desc="Brief summary of the birth chart")

    category: str = dspy.OutputField(
        desc="Question category: career|relationships|health|timing|spiritual|general"
    )
    relevant_houses: str = dspy.OutputField(
        desc="Comma-separated house numbers relevant to this question (e.g., '1,7,10')"
    )
    relevant_planets: str = dspy.OutputField(
        desc="Comma-separated planet codes relevant to this question (e.g., 'SU,MO,VE')"
    )
    reasoning: str = dspy.OutputField(
        desc="Brief explanation of why these houses and planets are relevant"
    )


class ExtractChartData(dspy.Signature):
    """Extract and focus on chart data relevant to the classified question category."""

    full_chart: str = dspy.InputField(desc="Complete birth chart data")
    category: str = dspy.InputField(desc="Question category from classification")
    relevant_houses: str = dspy.InputField(desc="House numbers to focus on")
    relevant_planets: str = dspy.InputField(desc="Planet codes to focus on")

    relevant_data: str = dspy.OutputField(
        desc="Extracted chart factors relevant to this question, formatted clearly"
    )
    key_factors: str = dspy.OutputField(
        desc="The 3-5 most important astrological factors for this question"
    )


class AnalyzeChart(dspy.Signature):
    """Analyze the relevant chart data to formulate an astrological interpretation."""

    question: str = dspy.InputField(desc="The user's original question")
    relevant_data: str = dspy.InputField(desc="Filtered relevant chart data")
    key_factors: str = dspy.InputField(desc="Most important factors to consider")
    persona_context: str = dspy.InputField(desc="Astrologer persona style and approach")
    conversation_history: str = dspy.InputField(desc="Previous conversation for context")

    analysis: str = dspy.OutputField(
        desc="Detailed astrological analysis addressing the question"
    )
    key_insights: str = dspy.OutputField(
        desc="3-5 bullet point insights from the analysis"
    )
    timing_notes: str = dspy.OutputField(
        desc="Any timing-related observations from dashas or transits"
    )


class GenerateResponse(dspy.Signature):
    """Generate a natural, persona-appropriate response to the user."""

    question: str = dspy.InputField(desc="The user's original question")
    analysis: str = dspy.InputField(desc="The astrological analysis")
    key_insights: str = dspy.InputField(desc="Key insights to communicate")
    timing_notes: str = dspy.InputField(desc="Timing observations")
    persona_style: str = dspy.InputField(desc="The persona's communication style")

    response: str = dspy.OutputField(
        desc="Natural, helpful response in the persona's voice addressing the user's question"
    )
    follow_ups: str = dspy.OutputField(
        desc="2-3 suggested follow-up questions the user might want to explore"
    )


class DirectResponse(dspy.Signature):
    """Generate a direct response for simple questions without full pipeline."""

    question: str = dspy.InputField(desc="The user's question")
    chart_data: str = dspy.InputField(desc="Relevant chart data")
    persona_context: str = dspy.InputField(desc="Astrologer persona style")
    conversation_history: str = dspy.InputField(desc="Previous conversation")

    response: str = dspy.OutputField(desc="Direct, helpful response in persona's voice")
    follow_ups: str = dspy.OutputField(desc="2-3 suggested follow-up questions")

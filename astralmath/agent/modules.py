"""
DSPy Modules for the Vedic Astrology Agent.

Implements a 4-stage pipeline:
1. QuestionClassifier - Classify question type and identify relevant chart areas
2. ChartExtractor - Extract relevant data for the question
3. ChartAnalyzer - Perform astrological analysis
4. ResponseGenerator - Generate persona-appropriate response
"""

import dspy
from typing import Dict, List, Any, Optional

from .signatures import (
    ClassifyQuestion,
    ExtractChartData,
    AnalyzeChart,
    GenerateResponse,
    DirectResponse,
)


class QuestionClassifier(dspy.Module):
    """Classify incoming questions to route to appropriate analysis."""

    def __init__(self):
        super().__init__()
        self.classify = dspy.ChainOfThought(ClassifyQuestion)

    def forward(self, question: str, chart_summary: str):
        return self.classify(question=question, chart_summary=chart_summary)


class ChartExtractor(dspy.Module):
    """Extract relevant chart data based on question classification."""

    def __init__(self):
        super().__init__()
        self.extract = dspy.ChainOfThought(ExtractChartData)

    def forward(
        self,
        full_chart: str,
        category: str,
        relevant_houses: str,
        relevant_planets: str,
    ):
        return self.extract(
            full_chart=full_chart,
            category=category,
            relevant_houses=relevant_houses,
            relevant_planets=relevant_planets,
        )


class ChartAnalyzer(dspy.Module):
    """Analyze chart data to answer the question."""

    def __init__(self):
        super().__init__()
        self.analyze = dspy.ChainOfThought(AnalyzeChart)

    def forward(
        self,
        question: str,
        relevant_data: str,
        key_factors: str,
        persona_context: str,
        conversation_history: str,
    ):
        return self.analyze(
            question=question,
            relevant_data=relevant_data,
            key_factors=key_factors,
            persona_context=persona_context,
            conversation_history=conversation_history,
        )


class ResponseGenerator(dspy.Module):
    """Generate natural response in persona's voice."""

    def __init__(self):
        super().__init__()
        self.generate = dspy.ChainOfThought(GenerateResponse)

    def forward(
        self,
        question: str,
        analysis: str,
        key_insights: str,
        timing_notes: str,
        persona_style: str,
    ):
        return self.generate(
            question=question,
            analysis=analysis,
            key_insights=key_insights,
            timing_notes=timing_notes,
            persona_style=persona_style,
        )


class SimpleResponder(dspy.Module):
    """Simple single-step responder for straightforward questions."""

    def __init__(self):
        super().__init__()
        self.respond = dspy.ChainOfThought(DirectResponse)

    def forward(
        self,
        question: str,
        chart_data: str,
        persona_context: str,
        conversation_history: str,
    ):
        return self.respond(
            question=question,
            chart_data=chart_data,
            persona_context=persona_context,
            conversation_history=conversation_history,
        )


class VedicAstrologyAgent(dspy.Module):
    """
    Full 4-stage pipeline for Vedic astrology consultations.

    Pipeline: Classify -> Extract -> Analyze -> Respond

    This agent:
    1. Classifies the question to identify relevant chart areas
    2. Extracts relevant data from the full chart
    3. Analyzes the data considering persona and conversation context
    4. Generates a natural response in the persona's voice
    """

    def __init__(self):
        super().__init__()
        self.classifier = QuestionClassifier()
        self.extractor = ChartExtractor()
        self.analyzer = ChartAnalyzer()
        self.responder = ResponseGenerator()
        self.simple_responder = SimpleResponder()

    def forward(
        self,
        question: str,
        chart_data: str,
        chart_summary: str,
        persona: Dict[str, Any],
        conversation_history: str,
        use_full_pipeline: bool = True,
    ) -> Dict[str, Any]:
        """
        Process a user question through the pipeline.

        Args:
            question: User's question
            chart_data: Full chart data as formatted string
            chart_summary: Brief chart summary for classification
            persona: Persona dictionary with 'style' and 'system_prompt'
            conversation_history: Formatted previous conversation
            use_full_pipeline: If True, use 4-stage pipeline; else use simple responder

        Returns:
            Dict with 'response', 'follow_ups', 'category', 'insights'
        """
        persona_context = persona.get("system_prompt", "")
        persona_style = persona.get("style", "")

        if not use_full_pipeline:
            # Use simple single-step response
            result = self.simple_responder(
                question=question,
                chart_data=chart_data,
                persona_context=persona_context,
                conversation_history=conversation_history,
            )
            return {
                "response": result.response,
                "follow_ups": self._parse_follow_ups(result.follow_ups),
                "category": "general",
                "insights": [],
            }

        # Stage 1: Classify the question
        classification = self.classifier(
            question=question, chart_summary=chart_summary
        )

        # Stage 2: Extract relevant chart data
        extraction = self.extractor(
            full_chart=chart_data,
            category=classification.category,
            relevant_houses=classification.relevant_houses,
            relevant_planets=classification.relevant_planets,
        )

        # Stage 3: Analyze the chart
        analysis = self.analyzer(
            question=question,
            relevant_data=extraction.relevant_data,
            key_factors=extraction.key_factors,
            persona_context=persona_context,
            conversation_history=conversation_history,
        )

        # Stage 4: Generate response
        response = self.responder(
            question=question,
            analysis=analysis.analysis,
            key_insights=analysis.key_insights,
            timing_notes=analysis.timing_notes,
            persona_style=persona_style,
        )

        return {
            "response": response.response,
            "follow_ups": self._parse_follow_ups(response.follow_ups),
            "category": classification.category,
            "insights": self._parse_insights(analysis.key_insights),
            "reasoning": classification.reasoning,
        }

    def _parse_follow_ups(self, follow_ups: str) -> List[str]:
        """Parse follow-up questions from string to list."""
        if not follow_ups:
            return []
        # Split by newlines or numbered items
        items = []
        for line in follow_ups.strip().split("\n"):
            line = line.strip()
            # Remove leading numbers, bullets, or dashes
            if line and len(line) > 2:
                clean = line.lstrip("0123456789.-) ").strip()
                if clean and clean not in items:
                    items.append(clean)
        return items[:3]  # Max 3 follow-ups

    def _parse_insights(self, insights: str) -> List[str]:
        """Parse insights from string to list."""
        if not insights:
            return []
        items = []
        for line in insights.strip().split("\n"):
            line = line.strip()
            if line and len(line) > 2:
                clean = line.lstrip("0123456789.-•*) ").strip()
                if clean and clean not in items:
                    items.append(clean)
        return items[:5]  # Max 5 insights

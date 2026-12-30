"""Ten-year Personal Year forecast.

Calculation: day + month + each forecast calendar year, reduced to 1-9.
Interpretations are general, traditional numerology themes authored for Energyy
Decode; they are not extracted from the user's course PDFs and are not predictions.
"""
from __future__ import annotations

from datetime import date
from typing import Any

from app.engines.numerology import digit_sum, reduce_number

PERSONAL_YEAR_THEMES: dict[int, dict[str, Any]] = {
    1: {
        "theme": "Beginnings and initiative",
        "focus": ["starting projects", "independence", "setting direction"],
        "watch_points": ["impatience", "taking on too much too quickly"],
        "reflection": "What new direction is worth committing to this year?",
    },
    2: {
        "theme": "Patience and cooperation",
        "focus": ["partnerships", "listening", "steady relationship-building"],
        "watch_points": ["over-sensitivity", "indecision", "rushing outcomes"],
        "reflection": "Where would cooperation and patience improve the outcome?",
    },
    3: {
        "theme": "Expression and creativity",
        "focus": ["communication", "creative work", "learning and social connection"],
        "watch_points": ["scattered attention", "overcommitting", "lack of follow-through"],
        "reflection": "How can I express ideas while completing what I start?",
    },
    4: {
        "theme": "Structure and foundations",
        "focus": ["planning", "consistent effort", "systems and practical foundations"],
        "watch_points": ["rigidity", "work-life imbalance", "frustration with slow progress"],
        "reflection": "Which practical foundation needs consistent attention?",
    },
    5: {
        "theme": "Change and exploration",
        "focus": ["adaptability", "new experiences", "reviewing routines and options"],
        "watch_points": ["impulsiveness", "instability", "unconsidered commitments"],
        "reflection": "Which changes are constructive, and which need more thought?",
    },
    6: {
        "theme": "Responsibility and relationships",
        "focus": ["family and community", "care and responsibility", "home and harmony"],
        "watch_points": ["taking responsibility for everyone", "perfectionism", "neglecting own needs"],
        "reflection": "How can I support others while maintaining healthy boundaries?",
    },
    7: {
        "theme": "Reflection and learning",
        "focus": ["study", "inner reflection", "specialist knowledge and review"],
        "watch_points": ["isolation", "over-analysis", "withdrawing from useful support"],
        "reflection": "What do I need to understand more deeply before acting?",
    },
    8: {
        "theme": "Management and material goals",
        "focus": ["leadership", "financial organisation", "accountability and execution"],
        "watch_points": ["overwork", "control", "risk-taking without due diligence"],
        "reflection": "Are my ambitions supported by a realistic plan?",
    },
    9: {
        "theme": "Completion and release",
        "focus": ["finishing long-running work", "reviewing priorities", "service and perspective"],
        "watch_points": ["holding on to what has ended", "emotional overload", "starting too many new commitments"],
        "reflection": "What should I complete, simplify or consciously let go of?",
    },
}


def personal_year_forecast(
    dob: str, start_year: int | None = None, years: int = 10
) -> dict[str, Any]:
    """Return a consecutive calendar-year Personal Year forecast.

    By default, the forecast starts with the next calendar year. The year count
    is limited to 10 so the paid report has a consistent, bounded scope.
    """
    try:
        parsed = date.fromisoformat(dob)
    except ValueError as exc:
        raise ValueError("DOB must be a valid YYYY-MM-DD date.") from exc
    if parsed.isoformat() != dob:
        raise ValueError("DOB must use YYYY-MM-DD format.")
    if years < 1 or years > 10:
        raise ValueError("Forecast length must be between 1 and 10 years.")

    first_year = date.today().year + 1 if start_year is None else start_year
    if first_year < parsed.year or first_year > 2200:
        raise ValueError("Start year must be between the birth year and 2200.")
    if first_year + years - 1 > 2200:
        raise ValueError("Forecast end year cannot exceed 2200.")

    rows = []
    for year in range(first_year, first_year + years):
        compound = digit_sum(f"{parsed.day:02d}{parsed.month:02d}{year}")
        number = reduce_number(compound)
        theme = PERSONAL_YEAR_THEMES[number]
        rows.append({
            "year": year,
            "compound_number": compound,
            "personal_year": number,
            **theme,
        })

    return {
        "method": "calendar_year",
        "birth_date": dob,
        "start_year": first_year,
        "end_year": first_year + years - 1,
        "years": rows,
        "interpretation_basis": (
            "General traditional numerology themes authored for Energyy Decode. "
            "They are not sourced from the user's uploaded course PDFs."
        ),
        "notice": (
            "Numerology is a belief-based reflective practice, not a scientifically "
            "validated way to predict events. Use this forecast for reflection, not "
            "as a substitute for professional financial, medical or legal advice."
        ),
    }

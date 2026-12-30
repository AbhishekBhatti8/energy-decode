"""Assembler for the Energyy Decode ₹999 personalised numerology report.

This module combines deterministic engine outputs into a stable report payload.
It does not handle payment, persistence, PDF rendering or AI-generated prose.
"""
from __future__ import annotations

from datetime import date
from typing import Any

from app.engines.numerology import (
    FRIENDSHIP,
    birth_and_destiny,
    chaldean_name,
    house_number,
    lo_shu_grid,
    mobile_analysis,
)
from app.engines.mobile_selection import compare_mobile_numbers, select_mobile_total
from app.engines.personal_year_forecast import personal_year_forecast
from app.engines.report_enrichment import build_report_enrichment


REPORT_PRODUCT = {
    "product_code": "NUMEROLOGY_COMPLETE",
    "title": "Personalised Numerology Report",
    "price_inr": 999,
    "includes_mobile_analysis": True,
    "forecast_years": 10,
}


def _friendship_summary(dob: str) -> dict[str, Any]:
    numbers = birth_and_destiny(dob)
    birth = numbers["birth_number"]
    destiny = numbers["destiny_number"]
    birth_chart = FRIENDSHIP[birth]
    destiny_chart = FRIENDSHIP[destiny]
    common_lucky = sorted(birth_chart["lucky"] & destiny_chart["lucky"])
    combined_avoid = sorted(
        birth_chart["enemy"] | birth_chart["extreme_enemy"]
        | destiny_chart["enemy"] | destiny_chart["extreme_enemy"]
    )
    overlap_warnings = []
    for label, chart in (("birth_number", birth_chart), ("destiny_number", destiny_chart)):
        overlap = sorted(chart["enemy"] & chart["extreme_enemy"])
        if overlap:
            overlap_warnings.append({
                "chart": label,
                "numbers_in_both_enemy_categories": overlap,
            })
    return {
        "birth_number_chart": {
            "lucky": sorted(birth_chart["lucky"]),
            "enemy": sorted(birth_chart["enemy"]),
            "extreme_enemy": sorted(birth_chart["extreme_enemy"]),
            "neutral": sorted(birth_chart["neutral"]),
        },
        "destiny_number_chart": {
            "lucky": sorted(destiny_chart["lucky"]),
            "enemy": sorted(destiny_chart["enemy"]),
            "extreme_enemy": sorted(destiny_chart["extreme_enemy"]),
            "neutral": sorted(destiny_chart["neutral"]),
        },
        "common_lucky_numbers": common_lucky,
        "combined_enemy_and_extreme_enemy": combined_avoid,
        "source_chart_overlaps": overlap_warnings,
    }


def build_personalised_report(
    full_name: str,
    dob: str,
    mobile_number: str | None = None,
    candidate_mobile_numbers: list[str] | None = None,
    house_number_value: str | None = None,
    goal: str = "general",
    forecast_start_year: int | None = None,
) -> dict[str, Any]:
    """Build the calculation payload for the complete ₹999 report."""
    clean_name = full_name.strip()
    if not clean_name:
        raise ValueError("Full name is required.")
    if mobile_number and candidate_mobile_numbers:
        raise ValueError("Provide either mobile_number or candidate_mobile_numbers, not both.")
    if candidate_mobile_numbers is not None:
        if not candidate_mobile_numbers:
            raise ValueError("At least one candidate mobile number is required.")
        if len(candidate_mobile_numbers) > 20:
            raise ValueError("Compare up to 20 candidate mobile numbers.")
    profile = birth_and_destiny(dob)
    grid = lo_shu_grid(dob)
    mobile_section = None
    if mobile_number:
        mobile_section = {
            "mode": "single_number",
            "analysis": mobile_analysis(mobile_number, dob),
            "selection_guidance": select_mobile_total(dob, goal),
        }
    elif candidate_mobile_numbers:
        mobile_section = {
            "mode": "candidate_comparison",
            **compare_mobile_numbers(candidate_mobile_numbers, dob, goal),
        }

    enrichment = build_report_enrichment(
        full_name=clean_name,
        goal=goal,
        birth_number=profile["birth_number"],
        destiny_number=profile["destiny_number"],
        missing_digits=grid["missing"],
    )

    return {
        **enrichment,
        "report": {
            **REPORT_PRODUCT,
            "report_schema_version": "1.0",
            "generated_date": date.today().isoformat(),
            "status": "calculation_payload",
            "status_note": (
                "This is a report data payload, not a paid PDF or payment confirmation. "
                "Payment verification and customer access control must be added separately."
            ),
        },
        "personal_details": {
            "full_name": clean_name,
            "date_of_birth": dob,
        },
        "core_numbers": {
            **profile,
            "name_number": chaldean_name(clean_name),
        },
        "lo_shu": grid,
        "friendship_analysis": _friendship_summary(dob),
        "mobile_analysis": mobile_section,
        "house_number": house_number(house_number_value) if house_number_value else None,
        "ten_year_forecast": personal_year_forecast(
            dob=dob, start_year=forecast_start_year, years=10
        ),
        "methodology": {
            "birth_and_destiny_and_lo_shu": "User-provided Mobile Numerology Class 1 notes",
            "mobile_total_selection": "User-provided Mobile Numerology Class 1 and Class 2 notes",
            "mobile_pair_and_repeat_checks": "User-provided Mobile Numerology Class 3 notes",
            "ten_year_forecast": (
                "Energyy Decode general traditional Personal Year interpretation library; "
                "not included in the user's uploaded course PDFs."
            ),
        },
        "limitations": [
            "Numerology is a traditional belief-based practice and is not scientifically validated.",
            "The forecast describes reflective themes, not guaranteed events or outcomes.",
            "No health, fertility, accident, death, legal or financial outcome is diagnosed or predicted.",
            "The optional remedy and crystal guidance is general Energyy Decode editorial content, not a remedy mapping extracted from the uploaded wallpaper or yantra PDFs.",
            "Crystal recommendations are symbolic and optional; they are not scientifically established treatments or guaranteed remedies.",
            "Class 4 Vedic Grid patterns are not yet integrated because their full pattern catalogue needs source verification.",
        ],
    }

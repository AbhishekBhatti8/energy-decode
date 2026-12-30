"""Class 2 mobile-number selection and candidate comparison.

Class 2 total selection and Class 3 mobile-quality checks remain independent.
All interpretations are traditional, indicative numerology themes.
"""
from __future__ import annotations

from typing import Any

from app.engines.numerology import (
    FRIENDSHIP, GOOD_PAIRS, NEUTRAL_PAIRS, BAD_PAIRS,
    birth_and_destiny, lo_shu_grid, mobile_analysis,
)

# Class 2 pages 5-41: source Yog labels. This table is intentionally
# independent from the Class 3 good/neutral/bad pair lists.
CLASS2_PAIR_YOG = {
    "12": "shubh", "21": "shubh", "13": "shubh", "31": "shubh",
    "14": "ashubh", "41": "ashubh", "15": "shubh", "51": "shubh",
    "16": "ashubh", "61": "ashubh", "17": "sum", "71": "sum",
    "18": "ashubh", "81": "ashubh", "19": "shubh", "91": "shubh",
    "23": "ashubh", "32": "ashubh", "24": "sum", "42": "sum",
    "25": "shubh", "52": "shubh", "26": "ashubh", "62": "ashubh",
    "27": "ashubh", "72": "ashubh", "28": "ashubh", "82": "ashubh",
    "29": "shubh", "92": "shubh", "34": "ashubh", "43": "ashubh",
    "35": "sum", "53": "sum", "36": "sum", "63": "sum",
    "37": "shubh", "73": "shubh", "38": "shubh", "83": "shubh",
    "39": "sum", "93": "sum", "45": "ashubh", "54": "ashubh",
    "46": "ashubh", "64": "ashubh", "47": "shubh", "74": "shubh",
    "48": "ashubh", "84": "ashubh", "49": "sum", "94": "sum",
    "56": "sum", "65": "sum", "57": "shubh", "75": "shubh",
    "58": "sum", "85": "sum", "59": "sum", "95": "sum",
    "67": "ashubh", "76": "ashubh", "68": "ashubh", "86": "ashubh",
    "69": "shubh", "96": "shubh", "78": "shubh", "87": "shubh",
    "79": "sum", "97": "sum", "89": "sum", "98": "sum",
}

GOAL_LABELS = {
    "overall_balance": "Overall balance",
    "business_money": "Business, communication and money",
    "career_authority": "Career, confidence and authority",
    "love_relationship": "Love, relationships and marriage",
    "education_knowledge": "Education and knowledge",
    "travel": "Travel and opportunities",
    "general": "General suitability",
}


def _personal_sets(dob: str) -> dict[str, Any]:
    profile = birth_and_destiny(dob)
    b, d = profile["birth_number"], profile["destiny_number"]
    lucky = FRIENDSHIP[b]["lucky"] & FRIENDSHIP[d]["lucky"]
    avoid = (FRIENDSHIP[b]["enemy"] | FRIENDSHIP[b]["extreme_enemy"] |
             FRIENDSHIP[d]["enemy"] | FRIENDSHIP[d]["extreme_enemy"])
    grid = lo_shu_grid(dob)
    return {
        **profile,
        "common_lucky": sorted(lucky),
        "combined_enemy_extreme_enemy": sorted(avoid),
        "missing_grid_digits": grid["missing"],
        "grid": grid,
    }


def select_mobile_total(dob: str, goal: str = "general") -> dict[str, Any]:
    """Apply Class 2's total selection sequence, without Class 3 pair rules."""
    if goal not in GOAL_LABELS:
        raise ValueError(f"Unsupported goal. Choose one of: {', '.join(GOAL_LABELS)}")
    p = _personal_sets(dob)
    candidates = [1, 3, 5, 6]
    compatible = [n for n in candidates if n not in p["combined_enemy_extreme_enemy"]]
    missing_compatible = [n for n in compatible if n in p["missing_grid_digits"]]
    lucky_compatible = [n for n in compatible if n in p["common_lucky"]]

    if missing_compatible:
        # Preserve the explicit Class 1 worked-example priority: 5 is selected
        # ahead of other missing compatible roots when it is available.
        preferred_missing = [n for n in (5, 6, 3, 1) if n in missing_compatible]
        priority_reason = "Missing compatible totals are prioritised using the documented worked-example preference; common-lucky compatibility is shown separately."
        ranked = preferred_missing + [n for n in lucky_compatible if n not in preferred_missing]
        ranked += [n for n in compatible if n not in ranked]
        selection_mode = "missing_grid_priority"
    else:
        priority_reason = ("All beneficial totals are already present, or no compatible beneficial total is missing. "
                           "Prioritise compatible common-lucky numbers, then review the client's stated goal.")
        ranked = lucky_compatible + [n for n in compatible if n not in lucky_compatible]
        selection_mode = "conceptual_numerology_and_goal"

    return {
        **p,
        "goal": goal,
        "goal_label": GOAL_LABELS[goal],
        "universal_beneficial_candidates": candidates,
        "compatible_candidates": compatible,
        "missing_compatible_candidates": missing_compatible,
        "common_lucky_compatible_candidates": lucky_compatible,
        "ranked_candidate_totals": ranked,
        "selection_mode": selection_mode,
        "priority_reason": priority_reason,
        "human_review_required": not bool(compatible) or selection_mode == "conceptual_numerology_and_goal",
        "source": "Class 2 p.4; Class 1 pp.45-52",
    }


def compare_mobile_numbers(mobiles: list[str], dob: str,
                           goal: str = "general") -> dict[str, Any]:
    """Compare user-entered candidates using Class 2 selection + Class 3 checks."""
    if not mobiles:
        raise ValueError("Enter at least one mobile number.")
    if len(mobiles) > 20:
        raise ValueError("Compare up to 20 candidate mobile numbers at a time.")
    selection = select_mobile_total(dob, goal)
    ranked_totals = selection["ranked_candidate_totals"]
    rows = []
    for raw in mobiles:
        result = mobile_analysis(raw, dob)
        total = result["root_total"]
        class2_yogs = []
        for pair in result["pairs"]:
            yog = CLASS2_PAIR_YOG.get(pair["pair"], "unlisted")
            class2_yogs.append({"pair": pair["pair"], "class2_yog": yog,
                                "class3_status": pair["status"]})
        total_rank = ranked_totals.index(total) if total in ranked_totals else None
        bad_pairs = [p["pair"] for p in result["pairs"] if p["status"] == "bad"]
        class2_ashubh = [p["pair"] for p in class2_yogs if p["class2_yog"] == "ashubh"]
        unlisted = [p["pair"] for p in result["pairs"] if p["status"] == "unlisted"]
        repeated_bad = [r for r in result["repeated_digits"] if r["status"] == "bad"]
        # Transparent lexicographic ordering; no hidden or invented numerology score.
        rank_key = (
            1 if total_rank is None else 0,
            99 if total_rank is None else total_rank,
            len(bad_pairs),
            len(class2_ashubh),
            len(repeated_bad),
            result["zero_count"] > 2,
            result["mobile_number"].endswith("0"),
            len(unlisted),
        )
        rows.append({
            "mobile_number": result["mobile_number"],
            "compound_total": result["compound_total"],
            "root_total": total,
            "class2_total_eligible": total in selection["compatible_candidates"],
            "class2_total_rank": None if total_rank is None else total_rank + 1,
            "class2_pair_yogs": class2_yogs,
            "class3_pairs": result["pairs"],
            "class3_pair_summary": result["pair_summary"],
            "repeated_digits": result["repeated_digits"],
            "zero_count": result["zero_count"],
            "drawbacks_to_review": {
                "class3_bad_pairs": bad_pairs,
                "class2_ashubh_yogs": class2_ashubh,
                "unlisted_pairs": unlisted,
                "malefic_repeated_digits": repeated_bad,
                "more_than_two_zeroes": result["zero_count"] > 2,
                "zero_at_end": result["mobile_number"].endswith("0"),
            },
            "_rank_key": rank_key,
        })
    rows.sort(key=lambda r: r["_rank_key"])
    for index, row in enumerate(rows, start=1):
        row["suggested_order"] = index
        del row["_rank_key"]
    return {
        "selection": selection,
        "candidates": rows,
        "recommended_candidate": rows[0] if rows else None,
        "ranking_method": (
            "Class 2 compatible total and source priority first; then fewer Class 3 bad pairs, "
            "fewer Class 2 Ashubh Yog pairs, fewer malefic repeats, zero-rule flags and unlisted pairs. "
            "This is a transparent comparison aid, not a scientific or guaranteed outcome score."
        ),
        "interpretation_notice": (
            "Traditional numerology associations are indicative belief-based themes only. "
            "They do not establish or predict an individual's health, fertility, accident, death, "
            "legal or financial outcomes."
        ),
    }

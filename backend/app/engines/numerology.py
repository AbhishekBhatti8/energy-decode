"""Reusable numerology calculation primitives.

Calculations are deterministic; interpretations are traditional belief-based prompts,
not predictions or medical/financial/legal advice.
"""
from __future__ import annotations

from collections import Counter
from datetime import date
import re
from typing import Any

CHALDEAN_MAP = {
    **{c: 1 for c in "AIJQY"},
    **{c: 2 for c in "BKR"},
    **{c: 3 for c in "CGLS"},
    **{c: 4 for c in "DMT"},
    **{c: 5 for c in "EHNX"},
    **{c: 6 for c in "UVW"},
    **{c: 7 for c in "OZ"},
    **{c: 8 for c in "FP"},
}

# Source: user's uploaded Mobile Numerology Class 3, pages 6-10.
GOOD_PAIRS = {"12", "13", "31", "15", "51", "25", "52", "29", "92",
              "37", "73", "38", "83", "47", "74", "57", "75", "78",
              "87", "69", "96"}
NEUTRAL_PAIRS = {"17", "71", "19", "91", "21", "24", "42", "35", "53",
                 "36", "63", "39", "93", "49", "94", "56", "65", "58",
                 "85", "59", "95", "79", "97", "89", "98"}
BAD_PAIRS = {"14", "41", "16", "61", "18", "81", "23", "32", "26",
             "62", "27", "72", "28", "82", "34", "43", "45", "54",
             "46", "64", "48", "84", "67", "76", "68", "86"}
DOUBLE_STATUS = {"0": "neutral", "1": "good", "2": "neutral", "3": "good",
                 "4": "bad", "5": "good", "6": "good", "7": "bad",
                 "8": "bad", "9": "neutral"}
TRIPLE_STATUS = {"0": "caution", "1": "caution", "2": "caution",
                 "3": "good", "4": "bad", "5": "good", "6": "good",
                 "7": "bad", "8": "bad", "9": "bad"}

FRIENDSHIP = {
    1: {"lucky": {9, 2, 5, 3, 1}, "enemy": set(), "extreme_enemy": {8}, "neutral": {6, 4, 7}},
    2: {"lucky": {1, 5, 3}, "enemy": {9, 4}, "extreme_enemy": {8}, "neutral": {6, 2, 7}},
    3: {"lucky": {1, 5, 3, 2}, "enemy": set(), "extreme_enemy": {6}, "neutral": {7, 4, 8, 9}},
    4: {"lucky": {7, 6, 1}, "enemy": {9, 2, 4, 8}, "extreme_enemy": set(), "neutral": {3, 5}},
    5: {"lucky": {1, 2, 3, 5, 6}, "enemy": set(), "extreme_enemy": set(), "neutral": {7, 8, 9, 4}},
    6: {"lucky": {7, 5, 4, 6}, "enemy": {3}, "extreme_enemy": {3}, "neutral": {8, 9, 2, 1}},
    7: {"lucky": {4, 6, 5, 1}, "enemy": set(), "extreme_enemy": set(), "neutral": {3, 8, 9, 2, 7}},
    8: {"lucky": {5, 6, 3}, "enemy": {1, 2, 4, 8}, "extreme_enemy": {1, 2}, "neutral": {9, 7}},
    9: {"lucky": {1, 5, 3}, "enemy": {4, 2}, "extreme_enemy": set(), "neutral": {9, 8, 7, 6}},
}
LO_SHU_ORDER = (4, 9, 2, 3, 5, 7, 8, 1, 6)


def digit_sum(value: str | int) -> int:
    digits = re.sub(r"\D", "", str(value))
    if not digits:
        raise ValueError("At least one digit is required.")
    return sum(int(ch) for ch in digits)


def reduce_number(value: int, *, preserve_master: bool = False) -> int:
    if value < 0:
        raise ValueError("Number must be non-negative.")
    if preserve_master and value in {11, 22, 33}:
        return value
    while value > 9:
        value = sum(int(ch) for ch in str(value))
        if preserve_master and value in {11, 22, 33}:
            return value
    return value


def birth_and_destiny(dob: str) -> dict[str, int]:
    try:
        parsed = date.fromisoformat(dob)
    except ValueError as exc:
        raise ValueError("DOB must be a valid YYYY-MM-DD date.") from exc
    if parsed.isoformat() != dob:
        raise ValueError("DOB must use YYYY-MM-DD format.")
    return {
        "birth_number": reduce_number(digit_sum(str(parsed.day))),
        "destiny_number": reduce_number(digit_sum(parsed.strftime("%Y%m%d"))),
    }


def lo_shu_grid(dob: str) -> dict[str, Any]:
    parsed = date.fromisoformat(dob)
    # Class 1 examples include all DOB digits (including century digits).
    if parsed.isoformat() != dob:
        raise ValueError("DOB must use YYYY-MM-DD format.")
    counts = Counter(ch for ch in parsed.strftime("%d%m%Y") if ch != "0")
    return {
        "layout": [[4, 9, 2], [3, 5, 7], [8, 1, 6]],
        "counts": {str(n): counts[str(n)] for n in range(1, 10)},
        "missing": [n for n in range(1, 10) if counts[str(n)] == 0],
        "repeated": {str(n): counts[str(n)] for n in range(1, 10) if counts[str(n)] > 1},
        "zero_count": parsed.strftime("%d%m%Y").count("0"),
    }


def chaldean_name(name: str) -> dict[str, Any]:
    letters = [c for c in name.upper() if c.isalpha() and c in CHALDEAN_MAP]
    if not letters:
        raise ValueError("Name must contain letters A-Z.")
    values = [CHALDEAN_MAP[c] for c in letters]
    compound = sum(values)
    return {"name": name, "letter_values": values, "compound_number": compound,
            "root_number": reduce_number(compound)}


def house_number(number: str) -> dict[str, int]:
    digits = re.sub(r"\D", "", number)
    if not digits:
        raise ValueError("House number must contain at least one digit.")
    compound = int(digits)
    return {"compound_number": compound, "root_number": reduce_number(compound)}


def personal_year(dob: str, year: int) -> dict[str, int]:
    parsed = date.fromisoformat(dob)
    compound = digit_sum(f"{parsed.day:02d}{parsed.month:02d}{year}")
    return {"year": year, "compound_number": compound, "personal_year": reduce_number(compound)}


def mobile_analysis(mobile: str, dob: str) -> dict[str, Any]:
    digits = re.sub(r"\D", "", mobile)
    if len(digits) != 10:
        raise ValueError("Enter the 10-digit Indian mobile number without country code.")
    personal = birth_and_destiny(dob)
    grid = lo_shu_grid(dob)
    total = digit_sum(digits)
    total_root = reduce_number(total)
    pairs = [digits[i:i+2] for i in range(len(digits) - 1)]
    pair_rows = []
    for pair in pairs:
        status = ("bad" if pair in BAD_PAIRS else
                  "good" if pair in GOOD_PAIRS else
                  "neutral" if pair in NEUTRAL_PAIRS else "unlisted")
        pair_rows.append({"pair": pair, "status": status})
    repeats = []
    for digit, count in Counter(digits).items():
        if count >= 2:
            status = DOUBLE_STATUS[digit] if count == 2 else TRIPLE_STATUS[digit]
            repeats.append({"digit": int(digit), "count": count, "status": status})
    b, d = personal["birth_number"], personal["destiny_number"]
    common_lucky = sorted(FRIENDSHIP[b]["lucky"] & FRIENDSHIP[d]["lucky"])
    common_enemy = sorted((FRIENDSHIP[b]["enemy"] | FRIENDSHIP[b]["extreme_enemy"] |
                           FRIENDSHIP[d]["enemy"] | FRIENDSHIP[d]["extreme_enemy"]))
    allowed_totals = [n for n in (1, 3, 5, 6) if n not in common_enemy]
    return {
        **personal, "mobile_number": digits, "compound_total": total,
        "root_total": total_root, "lo_shu": grid, "pairs": pair_rows,
        "pair_summary": {s: sum(p["status"] == s for p in pair_rows)
                         for s in ("good", "neutral", "bad", "unlisted")},
        "repeated_digits": repeats, "zero_count": digits.count("0"),
        "common_lucky_numbers": common_lucky, "combined_avoid_numbers": common_enemy,
        "traditional_preferred_totals": allowed_totals,
        "missing_personal_digits": grid["missing"],
        "source_rule_notes": [
            "The uploaded course notes prefer totals 1, 3, 5 or 6, filtered against the user's birth/destiny number.",
            "The course notes classify adjacent two-digit combinations separately from compound/root totals.",
            "Unlisted adjacent pairs are not automatically treated as neutral; they are returned as unlisted for review.",
            "Country code is excluded from Indian mobile pair analysis.",
        ],
        "cautions": [
            "Traditional numerology interpretations are belief-based and are not evidence of health, legal, relationship or financial outcomes.",
            "The course material contains overlapping classifications in some tables; ambiguous cases are flagged for human review rather than silently resolved."
        ],
    }


def numerology_profile(name: str, dob: str, house: str | None = None,
                       mobile: str | None = None, year: int | None = None) -> dict[str, Any]:
    result: dict[str, Any] = {
        "name_number": chaldean_name(name),
        **birth_and_destiny(dob),
        "lo_shu": lo_shu_grid(dob),
    }
    if house:
        result["house_number"] = house_number(house)
    if mobile:
        result["mobile"] = mobile_analysis(mobile, dob)
    if year is not None:
        result["personal_year"] = personal_year(dob, year)
    return result
